# SSL/TLS 安全通信系统

本项目使用 Python 标准库 `ssl` 与 `socket` 实现一个完整的 TLS 安全通信演示。课程中常说的 SSL 在现代实现里实际对应 TLS，本项目最低启用 TLS 1.2。

## 功能

- 生成本地自签名服务器证书
- TLS 服务端加载证书和私钥
- TLS 客户端验证服务器证书
- 客户端与服务器完成 TLS 握手
- 通过加密通道发送消息并接收响应
- 输出协议版本和加密套件

## 文件说明

- `generate_cert.py`：调用 OpenSSL 生成自签名证书和 RSA 私钥
- `tls_server.py`：TLS 服务端
- `tls_client.py`：TLS 客户端
- `tls_demo.py`：一键演示脚本
- `test_tls.py`：自动化测试
- `certs/`：运行后生成证书目录

## 使用的加密方法

本项目没有自行实现底层密码算法，而是直接调用 Python 标准库 `ssl` 和系统 OpenSSL 完成 TLS 安全通信。一次实际演示中协商出的协议和加密套件如下：

- 协议版本：`TLSv1.3`
- 加密套件：`TLS_AES_256_GCM_SHA384`

各部分作用如下：

- RSA 2048：用于生成服务器证书中的公私钥对，证书由 `generate_cert.py` 调用 OpenSSL 生成。
- SHA-256：用于自签名证书签名，证书生成命令中使用 `-sha256`。
- TLS 握手：客户端和服务端协商安全参数，并验证服务器证书身份。
- AES-256-GCM：TLS 1.3 握手完成后，用于保护应用层数据的机密性和完整性。
- SHA-384：作为 `TLS_AES_256_GCM_SHA384` 加密套件中的哈希算法，用于 TLS 内部密钥派生和完整性相关计算。

因此，本系统实现的安全目标包括：

- 身份认证：客户端验证服务端证书，确认连接的是可信服务器。
- 机密性：消息通过 TLS 加密通道传输，网络中无法直接看到明文。
- 完整性：TLS 会检测传输过程中数据是否被篡改。
- 防中间人攻击：客户端开启证书校验，避免只加密但不认证的问题。

## 运行过程

完整运行流程如下：

1. 运行 `generate_cert.py`，生成服务器私钥 `server.key` 和自签名证书 `server.crt`。
2. 运行 `tls_server.py`，服务端加载证书和私钥，开始监听 `127.0.0.1:8443`。
3. 运行 `tls_client.py`，客户端加载 `server.crt` 作为可信证书。
4. 客户端连接服务端，双方执行 TLS 握手。
5. 客户端验证服务端证书，验证通过后建立加密通道。
6. 客户端发送消息，TLS 自动加密、认证并传输数据。
7. 服务端通过 TLS 解密消息，读取明文内容。
8. 服务端返回响应，响应同样经过 TLS 加密保护。
9. 客户端接收响应并解密显示。

## 通信流程图

```mermaid
sequenceDiagram
    participant Cert as 证书生成脚本
    participant Server as TLS 服务端
    participant Client as TLS 客户端

    Cert->>Cert: 生成 RSA 2048 私钥 server.key
    Cert->>Cert: 使用 SHA-256 生成自签名证书 server.crt
    Server->>Server: 加载 server.crt 和 server.key
    Server->>Server: 监听 127.0.0.1:8443
    Client->>Client: 加载 server.crt 作为可信 CA
    Client->>Server: 发起 TCP 连接
    Client->>Server: ClientHello，声明支持的 TLS 版本和加密套件
    Server->>Client: ServerHello，选择 TLS_AES_256_GCM_SHA384
    Server->>Client: 发送服务器证书
    Client->>Client: 验证证书主机名和可信链
    Client->>Server: 完成 TLS 握手并协商会话密钥
    Client->>Server: 通过 AES-256-GCM 加密发送消息
    Server->>Server: TLS 解密并校验完整性
    Server->>Client: 通过 TLS 加密返回响应
    Client->>Client: TLS 解密响应并显示结果
```

## 运行方式

### 1. 生成证书

```bash
python3 generate_cert.py
```

生成结果：

- `certs/server.crt`
- `certs/server.key`

### 2. 启动服务端

```bash
python3 tls_server.py
```

默认监听：

- 地址：`127.0.0.1`
- 端口：`8443`

### 3. 启动客户端

另开一个终端：

```bash
python3 tls_client.py --message "Hello SSL/TLS"
```

客户端会验证服务器证书，完成 TLS 握手后发送消息。

### 4. 一键演示

```bash
python3 tls_demo.py
```

## 测试

在仓库根目录运行：

```bash
python3 -m pytest SSL/test_tls.py
```

## 安全说明

- 本项目直接调用标准库和 OpenSSL，不自行实现底层密码算法。
- TLS 握手阶段会协商密钥，后续通信内容会通过对称加密算法保护。
- 自签名证书只适合本地学习和实验，真实生产环境应使用受信任 CA 签发的证书。
- 代码强制客户端验证服务端证书，避免“只加密但不认证”的错误用法。
