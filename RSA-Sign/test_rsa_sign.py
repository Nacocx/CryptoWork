import json
import time
import pytest
from rsa_sign import generate_rsa_keys, sign, verify
from jwt_rsa import create_jwt, verify_jwt, decode_jwt_unsafe, b64url_encode, b64url_decode


class TestRSASignVerify:
    """RSA 签名验证测试"""

    @classmethod
    def setup_class(cls):
        cls.pub, cls.priv = generate_rsa_keys(bits=256)

    def test_sign_and_verify_valid_message(self):
        msg = b"Hello, RSA signing!"
        sig = sign(msg, self.priv)
        assert verify(msg, sig, self.pub)

    def test_tampered_message_fails(self):
        msg = b"Original message"
        sig = sign(msg, self.priv)
        assert not verify(b"Tampered message", sig, self.pub)

    def test_wrong_signature_fails(self):
        msg = b"Some message"
        sig = sign(msg, self.priv)
        wrong_sig = bytearray(sig)
        wrong_sig[0] ^= 0x01
        assert not verify(msg, bytes(wrong_sig), self.pub)

    def test_empty_message(self):
        msg = b""
        sig = sign(msg, self.priv)
        assert verify(msg, sig, self.pub)

    def test_binary_message(self):
        msg = bytes(range(256))
        sig = sign(msg, self.priv)
        assert verify(msg, sig, self.pub)

    def test_wrong_keypair_fails(self):
        msg = b"Cross-key test"
        sig = sign(msg, self.priv)
        other_pub, other_priv = generate_rsa_keys(bits=256)
        assert not verify(msg, sig, other_pub)

    def test_deterministic_verification(self):
        msg = b"Verify multiple times"
        sig = sign(msg, self.priv)
        for _ in range(10):
            assert verify(msg, sig, self.pub)


class TestJWT:
    """JWT RS256 测试"""

    @classmethod
    def setup_class(cls):
        cls.pub, cls.priv = generate_rsa_keys(bits=256)

    def test_create_and_verify_jwt(self):
        payload = {"sub": "user123", "name": "Bob", "iat": int(time.time())}
        token = create_jwt(payload, self.priv)
        result = verify_jwt(token, self.pub)
        assert result is not None
        assert result["sub"] == "user123"
        assert result["name"] == "Bob"

    def test_tampered_token_fails(self):
        payload = {"sub": "user123"}
        token = create_jwt(payload, self.priv)
        tampered = token[:-5] + "xxxxx"
        assert verify_jwt(tampered, self.pub) is None

    def test_tampered_payload_fails(self):
        payload = {"sub": "user123", "role": "user"}
        token = create_jwt(payload, self.priv)
        parts = token.split('.')
        fake = json.dumps({"sub": "attacker", "role": "admin"}, separators=(',', ':'))
        fake_b64 = b64url_encode(fake.encode('utf-8'))
        tampered = f"{parts[0]}.{fake_b64}.{parts[2]}"
        assert verify_jwt(tampered, self.pub) is None

    def test_decode_unsafe(self):
        payload = {"sub": "user123"}
        token = create_jwt(payload, self.priv)
        decoded = decode_jwt_unsafe(token)
        assert decoded is not None
        assert decoded["header"]["alg"] == "RS256"
        assert decoded["payload"]["sub"] == "user123"

    def test_invalid_token_format(self):
        assert verify_jwt("not.a.jwt.token.extra", self.pub) is None
        assert verify_jwt("just-one-part", self.pub) is None
        assert verify_jwt("", self.pub) is None

    def test_wrong_keypair_fails(self):
        payload = {"sub": "user123"}
        token = create_jwt(payload, self.priv)
        other_pub, other_priv = generate_rsa_keys(bits=256)
        assert verify_jwt(token, other_pub) is None

    def test_jwt_with_extra_headers(self):
        payload = {"sub": "user123"}
        token = create_jwt(payload, self.priv, extra_headers={"kid": "key-1"})
        decoded = decode_jwt_unsafe(token)
        assert decoded["header"]["kid"] == "key-1"


class TestBase64URL:
    """Base64url 编解码测试"""

    def test_roundtrip(self):
        for data in [b"hello", b"\x00\xff\x00", b"", b"a" * 100]:
            assert b64url_decode(b64url_encode(data)) == data

    def test_no_padding_chars(self):
        encoded = b64url_encode(b"test data!!")
        assert '=' not in encoded


if __name__ == '__main__':
    from outputColor import red, green, yellow, cyan, reset

    print(cyan + '=' * 40 + reset)
    print(yellow + '  RSA 签名 & JWT 测试套件' + reset)
    print(cyan + '=' * 40 + reset)
    print()

    test_classes = [TestRSASignVerify, TestJWT, TestBase64URL]
    passed = 0
    failed = 0

    for cls in test_classes:
        print(f'{cyan}{cls.__doc__}:{reset}')
        instance = cls()
        if hasattr(cls, 'setup_class'):
            cls.setup_class()
        for name in dir(instance):
            if not name.startswith('test_'):
                continue
            method = getattr(instance, name)
            doc = method.__doc__ or ''
            try:
                method()
                print(f'  {green}✓{reset} {name}  {doc}')
                passed += 1
            except Exception as e:
                print(f'  {red}✗{reset} {name}  {doc}')
                print(f'    {red}{e}{reset}')
                failed += 1
        print()

    total = passed + failed
    if failed == 0:
        print(f'{green}全部通过 ({total}/{total}){reset}')
    else:
        print(f'{red}失败: {failed}/{total}{reset}')
        import sys
        sys.exit(1)
