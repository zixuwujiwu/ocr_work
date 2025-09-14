"""
工具模块测试

测试utils模块中的功能。
"""

import logging
import pytest
from screenshot_ocr_tool.utils.file_utils import FileUtils


class TestFileUtils:
    """测试FileUtils类"""
    
    def test_get_file_extension(self):
        """测试获取文件扩展名"""
        assert FileUtils.get_file_extension("test.txt") == ".txt"
        assert FileUtils.get_file_extension("test.PNG") == ".png"
        assert FileUtils.get_file_extension("test") == ""
    
    def test_get_filename_without_extension(self):
        """测试获取不带扩展名的文件名"""
        assert FileUtils.get_filename_without_extension("test.txt") == "test"
        assert FileUtils.get_filename_without_extension("path/to/file.png") == "file"
    
    def test_generate_timestamp_filename(self):
        """测试生成时间戳文件名"""
        filename = FileUtils.generate_timestamp_filename("test", ".txt")
        assert filename.startswith("test_")
        assert filename.endswith(".txt")
        assert len(filename) > 10  # 应该包含时间戳
    
    def test_format_file_size(self):
        """测试格式化文件大小"""
        assert FileUtils.format_file_size(0) == "0 B"
        assert FileUtils.format_file_size(1024) == "1.00 KB"
        assert FileUtils.format_file_size(1024 * 1024) == "1.00 MB"
    
    def test_clean_filename(self):
        """测试清理文件名"""
        assert FileUtils.clean_filename("test<file>.txt") == "test_file_.txt"
        assert FileUtils.clean_filename("  test.txt  ") == "test.txt"
        assert FileUtils.clean_filename("test|file.txt") == "test_file.txt"
