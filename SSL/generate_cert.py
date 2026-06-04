import argparse
import ipaddress
import subprocess
from pathlib import Path


DEFAULT_CERT_DIR = Path(__file__).resolve().parent / "certs"


def build_subject_alt_name(hosts):
    entries = []
    for host in hosts:
        try:
            ipaddress.ip_address(host)
            entries.append(f"IP:{host}")
        except ValueError:
            entries.append(f"DNS:{host}")
    return ",".join(entries)


def generate_self_signed_cert(cert_dir=DEFAULT_CERT_DIR, hosts=None, days=365):
    hosts = hosts or ["localhost", "127.0.0.1"]
    cert_dir = Path(cert_dir)
    cert_dir.mkdir(parents=True, exist_ok=True)

    key_path = cert_dir / "server.key"
    cert_path = cert_dir / "server.crt"
    san = build_subject_alt_name(hosts)

    cmd = [
        "openssl",
        "req",
        "-x509",
        "-newkey",
        "rsa:2048",
        "-nodes",
        "-keyout",
        str(key_path),
        "-out",
        str(cert_path),
        "-sha256",
        "-days",
        str(days),
        "-subj",
        "/CN=localhost",
        "-addext",
        f"subjectAltName={san}",
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return cert_path, key_path


def main():
    parser = argparse.ArgumentParser(description="生成本地 TLS 自签名证书")
    parser.add_argument("--cert-dir", default=DEFAULT_CERT_DIR, type=Path)
    parser.add_argument("--days", default=365, type=int)
    parser.add_argument("--host", action="append", dest="hosts")
    args = parser.parse_args()

    cert_path, key_path = generate_self_signed_cert(args.cert_dir, args.hosts, args.days)
    print(f"证书已生成: {cert_path}")
    print(f"私钥已生成: {key_path}")


if __name__ == "__main__":
    main()
