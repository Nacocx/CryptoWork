import struct


def _left_rotate(n: int, b: int) -> int:
    """32位整数左旋转 b 位"""
    return ((n << b) | (n >> (32 - b))) & 0xFFFFFFFF


def sha1(data: bytes) -> str:
    """返回输入字节的 SHA-1 十六进制摘要（40字符）"""

    # 初始哈希值
    h0 = 0x67452301
    h1 = 0xEFCDAB89
    h2 = 0x98BADCFE
    h3 = 0x10325476
    h4 = 0xC3D2E1F0

    # 预处理：填充
    original_byte_len = len(data)
    original_bit_len = original_byte_len * 8

    # 追加 0x80
    data += b'\x80'

    # 填零直到长度 ≡ 56 mod 64（即 448 mod 512 位）
    while (len(data) % 64) != 56:
        data += b'\x00'

    # 追加64位大端序原始消息长度
    data += struct.pack('>Q', original_bit_len)

    # 逐块处理，每块512位（64字节）
    for i in range(0, len(data), 64):
        block = data[i:i + 64]

        # 拆分为16个32位大端序字
        w = list(struct.unpack('>16I', block))

        # 扩展至80个字
        for t in range(16, 80):
            w.append(_left_rotate(w[t - 3] ^ w[t - 8] ^ w[t - 14] ^ w[t - 16], 1))

        # 初始化工作变量
        a, b, c, d, e = h0, h1, h2, h3, h4

        # 主循环：80轮
        for t in range(80):
            if t <= 19:
                f = (b & c) | (~b & d)
                k = 0x5A827999
            elif t <= 39:
                f = b ^ c ^ d
                k = 0x6ED9EBA1
            elif t <= 59:
                f = (b & c) | (b & d) | (c & d)
                k = 0x8F1BBCDC
            else:
                f = b ^ c ^ d
                k = 0xCA62C1D6

            temp = (_left_rotate(a, 5) + f + e + k + w[t]) & 0xFFFFFFFF
            e = d
            d = c
            c = _left_rotate(b, 30)
            b = a
            a = temp

        # 将压缩后的值累加到当前哈希
        h0 = (h0 + a) & 0xFFFFFFFF
        h1 = (h1 + b) & 0xFFFFFFFF
        h2 = (h2 + c) & 0xFFFFFFFF
        h3 = (h3 + d) & 0xFFFFFFFF
        h4 = (h4 + e) & 0xFFFFFFFF

    # 输出最终摘要
    return f'{h0:08x}{h1:08x}{h2:08x}{h3:08x}{h4:08x}'


def sha1_file(filepath: str) -> str:
    """返回文件的 SHA-1 十六进制摘要"""
    with open(filepath, 'rb') as f:
        return sha1(f.read())


if __name__ == '__main__':
    import sys
    import os
    from outputColor import red, green, yellow, blue, cyan, magenta, reset, white

    def _print_banner():
        print(cyan + '=' * 56 + reset)
        print(yellow + '  SHA-1 哈希工具 (FIPS 180-4 纯 Python 实现)' + reset)
        print(cyan + '=' * 56 + reset)

    def _show_hash(label: str, data: bytes, color: str):
        digest = sha1(data)
        preview = data[:50].decode('utf-8', errors='replace')
        if len(data) > 50:
            preview += '...'
        print(f'{white}[{label}]{reset} {green}{preview}{reset}')
        print(f'  {magenta}SHA-1:{reset} {color}{digest}{reset}')
        print()

    _print_banner()

    if len(sys.argv) > 1:
        # 文件模式
        for filepath in sys.argv[1:]:
            if not os.path.exists(filepath):
                print(f'{red}[错误] 文件不存在: {filepath}{reset}')
                continue
            data = open(filepath, 'rb').read()
            fname = os.path.basename(filepath)
            _show_hash(fname, data, blue)
    else:
        # 交互演示
        print()
        print(f'{white}演示 — 计算示例字符串的哈希值:{reset}')
        print()

        samples = [
            b'',
            b'abc',
            b'The quick brown fox jumps over the lazy dog',
            b'Hello, World!',
        ]
        for s in samples:
            label = repr(s[:40].decode('utf-8', errors='replace'))
            if len(s) > 40:
                label += '...'
            _show_hash(label, s, blue)

        print(f'{cyan}用法:{reset}')
        print(f'  {green}python sha1.py <文件1> [文件2 ...]{reset}  — 计算文件哈希')
        print(f'  {green}python sha1.py{reset}                          — 此演示')
        print()
