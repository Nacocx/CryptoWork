import socket
import threading
import time

from generate_cert import generate_self_signed_cert
from tls_client import send_secure_message
from tls_server import run_server


def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def test_tls_client_server_roundtrip(tmp_path):
    cert_dir = tmp_path / "certs"
    cert_path, key_path = generate_self_signed_cert(cert_dir)
    port = find_free_port()

    server_thread = threading.Thread(
        target=run_server,
        kwargs={
            "host": "127.0.0.1",
            "port": port,
            "certfile": cert_path,
            "keyfile": key_path,
        },
        daemon=True,
    )
    server_thread.start()
    time.sleep(0.5)

    response = send_secure_message(
        host="localhost",
        port=port,
        message="secure hello",
        cafile=cert_path,
    )

    assert response == "服务器已通过 TLS 安全收到: secure hello"
