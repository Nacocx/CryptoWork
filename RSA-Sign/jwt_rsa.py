import json
import base64
import time
from rsa_sign import sign, verify, generate_rsa_keys
from outputColor import *


# =============================================
# Base64url 编解码
# =============================================

def b64url_encode(data: bytes) -> str:
    """Base64url 编码（无填充）"""
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('ascii')


def b64url_decode(s: str) -> bytes:
    """Base64url 解码"""
    rem = len(s) % 4
    if rem:
        s += '=' * (4 - rem)
    return base64.urlsafe_b64decode(s)


# =============================================
# JWT 创建 & 验证 (RS256)
# =============================================

def create_jwt(payload: dict, privkey, extra_headers: dict = None) -> str:
    """
    创建 JWT Token（RS256 算法）。
    payload 可以包含标准声明: sub, name, iat, exp 等。
    """
    header = {"alg": "RS256", "typ": "JWT"}
    if extra_headers:
        header.update(extra_headers)

    header_json = json.dumps(header, separators=(',', ':'), ensure_ascii=False)
    payload_json = json.dumps(payload, separators=(',', ':'), ensure_ascii=False)

    header_b64 = b64url_encode(header_json.encode('utf-8'))
    payload_b64 = b64url_encode(payload_json.encode('utf-8'))

    signing_input = f"{header_b64}.{payload_b64}".encode('utf-8')
    signature = sign(signing_input, privkey)
    signature_b64 = b64url_encode(signature)

    return f"{header_b64}.{payload_b64}.{signature_b64}"


def verify_jwt(token: str, pubkey) -> dict | None:
    """
    验证 JWT Token 并返回 payload 字典。
    签名无效或格式错误时返回 None。
    注意：此实现不验证 exp/iat/nbf 等声明，仅验证签名。
    """
    parts = token.split('.')
    if len(parts) != 3:
        return None

    header_b64, payload_b64, signature_b64 = parts

    try:
        header_bytes = b64url_decode(header_b64)
        signature_bytes = b64url_decode(signature_b64)
        payload_bytes = b64url_decode(payload_b64)
    except Exception:
        return None

    signing_input = f"{header_b64}.{payload_b64}".encode('utf-8')

    if not verify(signing_input, signature_bytes, pubkey):
        return None

    return json.loads(payload_bytes.decode('utf-8'))


def decode_jwt_unsafe(token: str) -> dict | None:
    """
    仅解码 JWT 的 header 和 payload（不验证签名）。
    用于调试查看 token 内容。
    """
    parts = token.split('.')
    if len(parts) < 2:
        return None
    try:
        header = json.loads(b64url_decode(parts[0]).decode('utf-8'))
        payload = json.loads(b64url_decode(parts[1]).decode('utf-8'))
        return {"header": header, "payload": payload}
    except Exception:
        return None


# =============================================
# 演示
# =============================================

if __name__ == "__main__":
    print(f"{cyan}{'=' * 56}{reset}")
    print(f"{yellow}  JWT + RSA 签名 (RS256){reset}")
    print(f"{cyan}{'=' * 56}{reset}")
    print()

    # 生成 RSA 密钥（演示用小密钥加快速度）
    print(f"{white}正在生成 RSA 密钥 (512-bit 素数)...{reset}")
    pub, priv = generate_rsa_keys(bits=512)
    n, e = pub
    print(f"{green}公钥: n={n.bit_length()}-bit{reset}")
    print(f"{green}私钥: n={n.bit_length()}-bit{reset}")
    print()

    # 构建 JWT payload
    now = int(time.time())
    payload = {
        "sub": "user@example.com",
        "name": "Alice",
        "iat": now,
        "exp": now + 3600,
        "role": "admin",
    }

    print(f"{cyan}Payload:{reset}")
    print(f"  {white}{json.dumps(payload, indent=2)}{reset}")
    print()

    # 创建 JWT
    token = create_jwt(payload, priv)
    print(f"{magenta}JWT Token:{reset}")
    print(f"  {white}{token[:80]}...{reset}")
    print()

    # 解码 JWT（不验证）
    decoded = decode_jwt_unsafe(token)
    print(f"{cyan}解码 Header:{reset} {blue}{decoded['header']}{reset}")
    print(f"{cyan}解码 Payload:{reset} {blue}{json.dumps(decoded['payload'], indent=2)}{reset}")
    print()

    # 验证 JWT
    verified_payload = verify_jwt(token, pub)
    print(f"{green}JWT 签名验证通过: {verified_payload is not None}{reset}")
    print()

    # 篡改检测
    tampered_token = token[:-5] + "xxxxx"  # 修改签名
    result = verify_jwt(tampered_token, pub)
    print(f"{'验证通过' if result else '验证失败'} | 篡改 JWT 验证: {red}{result is None}{reset}")

    # 篡改 payload
    parts = token.split('.')
    fake_payload = json.dumps({"sub": "attacker@evil.com", "role": "admin"}, separators=(',', ':'))
    fake_payload_b64 = b64url_encode(fake_payload.encode('utf-8'))
    tampered2 = f"{parts[0]}.{fake_payload_b64}.{parts[2]}"
    result2 = verify_jwt(tampered2, pub)
    print(f"{'验证通过' if result2 else '验证失败'} | 篡改 Payload 验证: {red}{result2 is None}{reset}")
