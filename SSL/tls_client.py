import argparse
import socket
import ssl
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_CA_CERT = BASE_DIR / "certs" / "server.crt"


def create_client_context(cafile=DEFAULT_CA_CERT):
    context = ssl.create_default_context(cafile=cafile)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.check_hostname = True
    context.verify_mode = ssl.CERT_REQUIRED
    return context


def send_secure_message(host="localhost", port=8443, message="Hello TLS", cafile=DEFAULT_CA_CERT):
    context = create_client_context(cafile)

    with socket.create_connection((host, port), timeout=5) as raw_socket:
        with context.wrap_socket(raw_socket, server_hostname=host) as tls_socket:
            print(f"TLS 握手完成，协议版本: {tls_socket.version()}")
            print(f"加密套件: {tls_socket.cipher()[0]}")
            tls_socket.sendall(message.encode("utf-8"))
            response = tls_socket.recv(4096).decode("utf-8")
            return response


def main():
    parser = argparse.ArgumentParser(description="TLS 安全通信客户端")
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", default=8443, type=int)
    parser.add_argument("--message", default="Hello TLS")
    parser.add_argument("--cafile", default=DEFAULT_CA_CERT, type=Path)
    args = parser.parse_args()

    response = send_secure_message(args.host, args.port, args.message, args.cafile)
    print(f"收到服务器响应: {response}")


if __name__ == "__main__":
    main()
