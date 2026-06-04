import time
from functools import wraps

from flask import Flask, jsonify, render_template, request

from jwt_rsa import create_jwt, decode_jwt_unsafe, verify_jwt
from rsa_sign import generate_rsa_keys


TOKEN_TTL_SECONDS = 3600

USERS = {
    "alice": {
        "password": "alice123",
        "name": "Alice",
        "role": "admin",
    },
    "bob": {
        "password": "bob123",
        "name": "Bob",
        "role": "user",
    },
}

PUBLIC_KEY, PRIVATE_KEY = generate_rsa_keys(bits=512)


def create_app():
    app = Flask(__name__)

    def token_payload_from_request():
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return None, "缺少 Bearer Token"

        token = auth_header.removeprefix("Bearer ").strip()
        payload = verify_jwt(token, PUBLIC_KEY)
        if payload is None:
            return None, "Token 签名无效或格式错误"

        exp = payload.get("exp")
        if not isinstance(exp, int) or exp < int(time.time()):
            return None, "Token 已过期"

        return payload, None

    def login_required(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            payload, error = token_payload_from_request()
            if error:
                return jsonify({"ok": False, "error": error}), 401
            return view(payload, *args, **kwargs)

        return wrapped

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.post("/api/login")
    def login():
        data = request.get_json(silent=True) or {}
        username = data.get("username", "")
        password = data.get("password", "")
        user = USERS.get(username)

        if user is None or user["password"] != password:
            return jsonify({"ok": False, "error": "用户名或密码错误"}), 401

        now = int(time.time())
        payload = {
            "sub": username,
            "name": user["name"],
            "role": user["role"],
            "iat": now,
            "exp": now + TOKEN_TTL_SECONDS,
        }
        token = create_jwt(payload, PRIVATE_KEY)
        return jsonify(
            {
                "ok": True,
                "token": token,
                "payload": payload,
                "expires_in": TOKEN_TTL_SECONDS,
            }
        )

    @app.get("/api/me")
    @login_required
    def me(payload):
        return jsonify({"ok": True, "user": payload})

    @app.get("/api/admin")
    @login_required
    def admin(payload):
        if payload.get("role") != "admin":
            return jsonify({"ok": False, "error": "需要 admin 权限"}), 403
        return jsonify(
            {
                "ok": True,
                "message": "管理员接口访问成功",
                "audit": {
                    "subject": payload["sub"],
                    "checked_at": int(time.time()),
                    "algorithm": "RS256",
                },
            }
        )

    @app.post("/api/debug/decode")
    def debug_decode():
        data = request.get_json(silent=True) or {}
        token = data.get("token", "")
        decoded = decode_jwt_unsafe(token)
        if decoded is None:
            return jsonify({"ok": False, "error": "Token 无法解码"}), 400
        return jsonify({"ok": True, "decoded": decoded})

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
