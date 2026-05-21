import os
import sys
import tempfile
import pytest
from sha1 import sha1, sha1_file


class TestSHA1KnownAnswers:
    """FIPS 180-4 标准测试向量"""

    def test_empty_string(self):
        """空字符串"""
        assert sha1(b'') == 'da39a3ee5e6b4b0d3255bfef95601890afd80709'

    def test_abc(self):
        assert sha1(b'abc') == 'a9993e364706816aba3e25717850c26c9cd0d89d'

    def test_quick_brown_fox(self):
        msg = b'The quick brown fox jumps over the lazy dog'
        assert sha1(msg) == '2fd4e1c67a2d28fced849ee1bb76e7391b93eb12'

    def test_448_bits(self):
        """448位（56字节）填充边界"""
        msg = b'a' * 56
        assert sha1(msg) == 'c2db330f6083854c99d4b5bfb6e8f29f201be699'

    def test_456_bits(self):
        """57字节 跨越448位边界"""
        msg = b'a' * 57
        assert sha1(msg) == 'f08f24908d682555111be7ff6f004e78283d989a'


class TestFileChangeDetection:
    """文件内容变化检测"""

    def test_identical_files_same_hash(self):
        """相同内容产生相同哈希"""
        with tempfile.NamedTemporaryFile(delete=False) as f1, \
             tempfile.NamedTemporaryFile(delete=False) as f2:
            f1.write(b'hello world')
            f2.write(b'hello world')

        try:
            assert sha1_file(f1.name) == sha1_file(f2.name)
        finally:
            os.unlink(f1.name)
            os.unlink(f2.name)

    def test_different_content_different_hash(self):
        """修改内容后哈希变化"""
        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(b'original content')
            original_path = f.name

        try:
            original_hash = sha1_file(original_path)
            with open(original_path, 'wb') as f:
                f.write(b'modified content')
            modified_hash = sha1_file(original_path)
            assert original_hash != modified_hash
        finally:
            os.unlink(original_path)

    def test_single_bit_change_produces_entirely_different_hash(self):
        """雪崩效应：单字节变化导致大面积位翻转"""
        h1 = sha1(b'\x00' * 64)
        h2 = sha1(b'\x00' * 63 + b'\x01')
        diff_bits = sum(
            bin(int(a, 16) ^ int(b, 16)).count('1')
            for a, b in zip(h1, h2)
        )
        assert diff_bits > 20, f'仅 {diff_bits} 位不同'

    def test_empty_file(self):
        """空文件"""
        with tempfile.NamedTemporaryFile(delete=False) as f:
            pass
        try:
            assert sha1_file(f.name) == sha1(b'')
        finally:
            os.unlink(f.name)

    def test_larger_file_consistency(self):
        """大文件多次哈希一致"""
        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(b'A' * 10000)

        try:
            h1 = sha1_file(f.name)
            h2 = sha1_file(f.name)
            assert h1 == h2
        finally:
            os.unlink(f.name)


if __name__ == '__main__':
    from outputColor import red, green, yellow, cyan, reset

    print(cyan + '=' * 40 + reset)
    print(yellow + '  SHA-1 测试套件' + reset)
    print(cyan + '=' * 40 + reset)
    print()

    # 收集所有测试
    test_classes = [TestSHA1KnownAnswers, TestFileChangeDetection]
    passed = 0
    failed = 0

    for cls in test_classes:
        print(f'{cyan}{cls.__doc__}:{reset}')
        for name in dir(cls):
            if not name.startswith('test_'):
                continue
            method = getattr(cls(), name)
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

    # 汇总
    total = passed + failed
    if failed == 0:
        print(f'{green}全部通过 ({total}/{total}){reset}')
    else:
        print(f'{red}失败: {failed}/{total}{reset}')
        sys.exit(1)
