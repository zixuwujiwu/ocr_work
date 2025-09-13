"""
文件工具

提供文件操作相关的工具函数。
"""

import os
import shutil
import logging
from pathlib import Path
from typing import Optional, List, Tuple
from datetime import datetime


class FileUtils:
    """文件工具类"""
    
    @staticmethod
    def ensure_directory(path: str) -> bool:
        """
        确保目录存在
        
        Args:
            path: 目录路径
            
        Returns:
            是否成功
        """
        try:
            Path(path).mkdir(parents=True, exist_ok=True)
            return True
        except Exception as e:
            logging.error(f"创建目录失败: {e}")
            return False
    
    @staticmethod
    def get_file_size(file_path: str) -> int:
        """
        获取文件大小
        
        Args:
            file_path: 文件路径
            
        Returns:
            文件大小（字节）
        """
        try:
            return os.path.getsize(file_path)
        except Exception as e:
            logging.error(f"获取文件大小失败: {e}")
            return 0
    
    @staticmethod
    def get_file_extension(file_path: str) -> str:
        """
        获取文件扩展名
        
        Args:
            file_path: 文件路径
            
        Returns:
            文件扩展名
        """
        return Path(file_path).suffix.lower()
    
    @staticmethod
    def get_filename_without_extension(file_path: str) -> str:
        """
        获取不带扩展名的文件名
        
        Args:
            file_path: 文件路径
            
        Returns:
            不带扩展名的文件名
        """
        return Path(file_path).stem
    
    @staticmethod
    def generate_timestamp_filename(prefix: str = "", suffix: str = "", 
                                  extension: str = ".txt") -> str:
        """
        生成带时间戳的文件名
        
        Args:
            prefix: 前缀
            suffix: 后缀
            extension: 扩展名
            
        Returns:
            生成的文件名
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        parts = []
        if prefix:
            parts.append(prefix)
        parts.append(timestamp)
        if suffix:
            parts.append(suffix)
        
        filename = "_".join(parts) + extension
        return filename
    
    @staticmethod
    def is_file_exists(file_path: str) -> bool:
        """
        检查文件是否存在
        
        Args:
            file_path: 文件路径
            
        Returns:
            文件是否存在
        """
        return os.path.isfile(file_path)
    
    @staticmethod
    def is_directory_exists(dir_path: str) -> bool:
        """
        检查目录是否存在
        
        Args:
            dir_path: 目录路径
            
        Returns:
            目录是否存在
        """
        return os.path.isdir(dir_path)
    
    @staticmethod
    def delete_file(file_path: str) -> bool:
        """
        删除文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            是否删除成功
        """
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                return True
            return False
        except Exception as e:
            logging.error(f"删除文件失败: {e}")
            return False
    
    @staticmethod
    def copy_file(src_path: str, dst_path: str) -> bool:
        """
        复制文件
        
        Args:
            src_path: 源文件路径
            dst_path: 目标文件路径
            
        Returns:
            是否复制成功
        """
        try:
            shutil.copy2(src_path, dst_path)
            return True
        except Exception as e:
            logging.error(f"复制文件失败: {e}")
            return False
    
    @staticmethod
    def move_file(src_path: str, dst_path: str) -> bool:
        """
        移动文件
        
        Args:
            src_path: 源文件路径
            dst_path: 目标文件路径
            
        Returns:
            是否移动成功
        """
        try:
            shutil.move(src_path, dst_path)
            return True
        except Exception as e:
            logging.error(f"移动文件失败: {e}")
            return False
    
    @staticmethod
    def get_directory_size(dir_path: str) -> int:
        """
        获取目录大小
        
        Args:
            dir_path: 目录路径
            
        Returns:
            目录大小（字节）
        """
        try:
            total_size = 0
            for dirpath, dirnames, filenames in os.walk(dir_path):
                for filename in filenames:
                    file_path = os.path.join(dirpath, filename)
                    if os.path.exists(file_path):
                        total_size += os.path.getsize(file_path)
            return total_size
        except Exception as e:
            logging.error(f"获取目录大小失败: {e}")
            return 0
    
    @staticmethod
    def list_files_in_directory(dir_path: str, 
                               extensions: Optional[List[str]] = None) -> List[str]:
        """
        列出目录中的文件
        
        Args:
            dir_path: 目录路径
            extensions: 文件扩展名过滤列表
            
        Returns:
            文件路径列表
        """
        try:
            files = []
            if not os.path.exists(dir_path):
                return files
            
            for filename in os.listdir(dir_path):
                file_path = os.path.join(dir_path, filename)
                if os.path.isfile(file_path):
                    if extensions:
                        ext = FileUtils.get_file_extension(file_path)
                        if ext in extensions:
                            files.append(file_path)
                    else:
                        files.append(file_path)
            
            return sorted(files)
        except Exception as e:
            logging.error(f"列出目录文件失败: {e}")
            return []
    
    @staticmethod
    def get_file_info(file_path: str) -> dict:
        """
        获取文件信息
        
        Args:
            file_path: 文件路径
            
        Returns:
            文件信息字典
        """
        try:
            if not os.path.exists(file_path):
                return {}
            
            stat = os.stat(file_path)
            path_obj = Path(file_path)
            
            return {
                'name': path_obj.name,
                'stem': path_obj.stem,
                'suffix': path_obj.suffix,
                'size': stat.st_size,
                'created': datetime.fromtimestamp(stat.st_ctime),
                'modified': datetime.fromtimestamp(stat.st_mtime),
                'accessed': datetime.fromtimestamp(stat.st_atime),
                'is_file': path_obj.is_file(),
                'is_dir': path_obj.is_dir(),
            }
        except Exception as e:
            logging.error(f"获取文件信息失败: {e}")
            return {}
    
    @staticmethod
    def format_file_size(size_bytes: int) -> str:
        """
        格式化文件大小
        
        Args:
            size_bytes: 文件大小（字节）
            
        Returns:
            格式化后的文件大小字符串
        """
        if size_bytes == 0:
            return "0 B"
        
        size_names = ["B", "KB", "MB", "GB", "TB"]
        i = 0
        size = float(size_bytes)
        
        while size >= 1024.0 and i < len(size_names) - 1:
            size /= 1024.0
            i += 1
        
        return f"{size:.2f} {size_names[i]}"
    
    @staticmethod
    def clean_filename(filename: str) -> str:
        """
        清理文件名，移除非法字符
        
        Args:
            filename: 原始文件名
            
        Returns:
            清理后的文件名
        """
        # Windows文件名非法字符
        illegal_chars = '<>:"/\\|?*'
        
        for char in illegal_chars:
            filename = filename.replace(char, '_')
        
        # 移除首尾空格和点
        filename = filename.strip(' .')
        
        # 限制长度
        if len(filename) > 200:
            filename = filename[:200]
        
        return filename








