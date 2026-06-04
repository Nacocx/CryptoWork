# JWT 身份认证系统

本项目使用 Flask 搭建后端接口，并复用当前目录中的 `rsa_sign.py` 和 `jwt_rsa.py` 实现 JWT 的签发与验证。JWT 签名算法为 RS256 风格：先对 `header.payload` 计算 SHA-256 哈希，再使用 RSA 私钥签名；验证时使用 RSA 公钥校验签名。

## 功能

- 用户登录并签发 JWT
- 使用 RSA 私钥签名 JWT
- 使用 RSA 公钥验证 JWT
- 校验 Token 过期时间 `exp`
- 受保护接口 `/api/me`
- 管理员权限接口 `/api/admin`
- 前端展示 Token、Payload 和接口响应
- 支持篡改 Token 后验证失败演示

## 文件说明

- `app.py`：Flask 后端应用
- `templates/index.html`：简单 HTML 前端
- `static/styles.css`：页面样式
- `static/app.js`：前端交互逻辑
- `jwt_rsa.py`：JWT 创建、签名验证和解码
- `rsa_sign.py`：RSA + SHA-256 数字签名
- `test_auth_app.py`：身份认证系统测试

## 测试账号

| 用户名 | 密码 | 角色 |
| --- | --- | --- |
| `alice` | `alice123` | `admin` |
| `bob` | `bob123` | `user` |

## 运行方式

安装依赖：

```bash
python3 -m pip install -r RSA-Sign/requirements.txt
```

在仓库根目录运行：

```bash
python3 RSA-Sign/app.py
```

然后浏览器打开：

```text
http://127.0.0.1:5000
```

## 接口说明

### 登录

```http
POST /api/login
```

请求体：

```json
{
  "username": "alice",
  "password": "alice123"
}
```

返回 JWT：

```json
{
  "ok": true,
  "token": "header.payload.signature",
  "payload": {
    "sub": "alice",
    "name": "Alice",
    "role": "admin",
    "iat": 1710000000,
    "exp": 1710003600
  }
}
```

### 访问当前用户

```http
GET /api/me
Authorization: Bearer <token>
```

### 访问管理员接口

```http
GET /api/admin
Authorization: Bearer <token>
```

只有 `role` 为 `admin` 的用户可以访问。

## 认证流程

```mermaid
sequenceDiagram
    participant User as 用户
    participant Frontend as HTML 前端
    participant Flask as Flask 后端
    participant JWT as RSA-Sign JWT 模块

    User->>Frontend: 输入用户名和密码
    Frontend->>Flask: POST /api/login
    Flask->>Flask: 校验用户名和密码
    Flask->>JWT: 使用 RSA 私钥签名 header.payload
    JWT-->>Flask: 返回 JWT Token
    Flask-->>Frontend: 返回 Token 和 Payload
    Frontend->>Frontend: 保存 Token 到 localStorage
    User->>Frontend: 点击访问受保护接口
    Frontend->>Flask: GET /api/me，携带 Authorization Bearer Token
    Flask->>JWT: 使用 RSA 公钥验证 Token 签名
    Flask->>Flask: 检查 exp 是否过期
    Flask-->>Frontend: 返回用户信息
```

## 测试

在仓库根目录运行：

```bash
python3 -m pytest RSA-Sign/test_auth_app.py
```

## 安全说明

- 当前用户表写在代码中，仅用于课程演示。
- JWT 使用 RSA 私钥签名，服务端用公钥验证，能检测 Payload 或签名是否被篡改。
- 后端会检查 `exp`，过期 Token 会被拒绝。
- 生产环境还应使用 HTTPS、强密码哈希、数据库用户表、刷新 Token 和更严格的密钥管理。
