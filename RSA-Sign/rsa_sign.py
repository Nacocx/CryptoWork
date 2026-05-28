import hashlib
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from RSA.rsa_block import generate_rsa_keys, encrypt_int, decrypt_int
from outputColor import *


def sign(message: bytes, privkey) -> bytes:
    """使用 RSA 私钥对消息的 SHA-256 哈希进行签名"""
    n, _ = privkey
    k = (n.bit_length() + 7) // 8
    msg_hash = hashlib.sha256(message).digest()
    m = int.from_bytes(msg_hash, 'big')
    if m >= n:
        raise ValueError('哈希值超出模数，需要更大的密钥')
    s = decrypt_int(m, privkey)   # s = hash^d mod n
    return s.to_bytes(k, 'big')


def verify(message: bytes, signature: bytes, pubkey) -> bool:
    """使用 RSA 公钥验证签名"""
    n, _ = pubkey
    k = (n.bit_length() + 7) // 8
    if len(signature) != k:
        return False
    s = int.from_bytes(signature, 'big')
    if s >= n:
        return False
    m = encrypt_int(s, pubkey)    # m = s^e mod n
    try:
        recovered_hash = m.to_bytes(32, 'big')
    except OverflowError:
        return False
    msg_hash = hashlib.sha256(message).digest()
    return recovered_hash == msg_hash


if __name__ == "__main__":
    print(f"{cyan}{'=' * 56}{reset}")
    print(f"{yellow}  RSA 数字签名 (SHA-256){reset}")
    print(f"{cyan}{'=' * 56}{reset}")
    print()

    print(f"{white}正在生成 1024-bit RSA 密钥 (两个 512-bit 素数)...{reset}")
    pub, priv = generate_rsa_keys(bits=512)
    n, e = pub
    n2, d = priv
    print(f"{green}公钥 (n={n.bit_length()}-bit, e={e}){reset}")
    print(f"{green}私钥 (n={n2.bit_length()}-bit, d={d.bit_length()}-bit){reset}")
    print()

    message = b"Hello, this is a signed message using RSA + SHA-256!"
    print(f"{cyan}原文: {reset}{white}{message.decode()}{reset}")
    print()

    sig = sign(message, priv)
    print(f"{magenta}签名 ({len(sig)} bytes): {sig.hex()[:80]}...{reset}")
    print()

    valid = verify(message, sig, pub)
    status = green + '✓ 有效' + reset if valid else red + '✗ 无效' + reset
    print(f"有效签名验证: {status}")

    tampered = message + b"tampered"
    valid_tampered = verify(tampered, sig, pub)
    status_t = green + '✓ 有效' + reset if valid_tampered else red + '✗ 无效' + reset
    print(f"篡改后验证:   {status_t}")
    print()

    wrong_sig = b'\x00' * len(sig)
    valid_wrong = verify(message, wrong_sig, pub)
    status_w = green + '✓ 有效' + reset if valid_wrong else red + '✗ 无效' + reset
    print(f"错误签名验证: {status_w}")
