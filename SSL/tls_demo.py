import socket
import threading
import time

from generate_cert import DEFAULT_CERT_DIR, generate_self_signed_cert
from tls_client import send_secure_message
from tls_server import run_server


def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def main():
    generate_self_signed_cert(DEFAULT_CERT_DIR)
    port = find_free_port()

    server_thread = threading.Thread(
        target=run_server,
        kwargs={"host": "127.0.0.1", "port": port},
        daemon=True,
    )
    server_thread.start()
    time.sleep(0.5)

    response = send_secure_message(
        host="localhost",
        port=port,
        message="这是一条经过 TLS 加密保护的消息",
    )
    print(response)


if __name__ == "__main__":
    main()
