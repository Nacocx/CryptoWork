import argparse
import socket
import ssl
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_CERT = BASE_DIR / "certs" / "server.crt"
DEFAULT_KEY = BASE_DIR / "certs" / "server.key"


def create_server_context(certfile=DEFAULT_CERT, keyfile=DEFAULT_KEY):
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(certfile=certfile, keyfile=keyfile)
    return context


def handle_client(tls_socket):
    data = tls_socket.recv(4096)
    if not data:
        return

    message = data.decode("utf-8")
    print(f"收到客户端密文解密后的消息: {message}")

    response = f"服务器已通过 TLS 安全收到: {message}"
    tls_socket.sendall(response.encode("utf-8"))


def run_server(host="127.0.0.1", port=8443, certfile=DEFAULT_CERT, keyfile=DEFAULT_KEY):
    context = create_server_context(certfile, keyfile)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((host, port))
        server_socket.listen(5)
        print(f"TLS 服务器启动: {host}:{port}")
        print(f"使用证书: {certfile}")

        while True:
            client_socket, address = server_socket.accept()
            with client_socket:
                with context.wrap_socket(client_socket, server_side=True) as tls_socket:
                    print(f"TLS 握手完成: {address}, 协议: {tls_socket.version()}")
                    handle_client(tls_socket)


def main():
    parser = argparse.ArgumentParser(description="TLS 安全通信服务器")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=8443, type=int)
    parser.add_argument("--certfile", default=DEFAULT_CERT, type=Path)
    parser.add_argument("--keyfile", default=DEFAULT_KEY, type=Path)
    args = parser.parse_args()
    run_server(args.host, args.port, args.certfile, args.keyfile)


if __name__ == "__main__":
    main()
