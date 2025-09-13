"""
文件管理模块

负责文件的保存和管理。
"""

import logging
import os
from pathlib import Path
from datetime import datetime
from typing import Optional, Tuple
from PIL import Image


class FileManagementModule:
    """文件管理模块"""
    
    def __init__(self, base_path: Optional[str] = None):
        """
        初始化文件管理模块
        
        Args:
            base_path: 基础保存路径
        """
        self.logger = logging.getLogger(__name__)
        self.base_path = Path(base_path) if base_path else Path.home() / "Documents" / "ScreenshotOCR"
        
        # 确保基础路径存在
        self.base_path.mkdir(parents=True, exist_ok=True)
    
    def save_text_file(self, text: str, filename: Optional[str] = None) -> Optional[str]:
        """
        保存文本文件到月度文件中
        
        Args:
            text: 文本内容
            filename: 文件名，如果为None则使用月度文件名
            
        Returns:
            保存的文件路径，失败返回None
        """
        try:
            if not text.strip():
                self.logger.warning("文本为空，无法保存")
                return None
            
            # 创建文本子目录和月份目录
            text_dir = self._get_text_directory()
            month_dir = self._get_month_directory(text_dir)
            
            # 生成月度文件名
            if filename is None:
                current_date = datetime.now()
                filename = f"{current_date.strftime('%Y%m')}.txt"
            
            file_path = month_dir / filename
            
            # 准备要追加的内容（带时间戳）
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            content_to_append = f"\n[{timestamp}]\n{text}\n"
            
            # 追加到文件（如果文件不存在则创建）
            with open(file_path, 'a', encoding='utf-8') as f:
                f.write(content_to_append)
            
            self.logger.info(f"文本已追加到月度文件: {file_path}")
            return str(file_path)
            
        except Exception as e:
            self.logger.error(f"保存文本文件失败: {e}")
            return None
    
    def save_image_file(self, image: Image.Image, filename: Optional[str] = None) -> Optional[str]:
        """
        保存图像文件到picture子目录
        
        Args:
            image: 图像对象
            filename: 文件名，如果为None则自动生成
            
        Returns:
            保存的文件路径，失败返回None
        """
        try:
            # 生成文件名
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screenshot_{timestamp}.png"
            
            # 创建图片子目录和月份目录
            picture_dir = self._get_picture_directory()
            month_dir = self._get_month_directory(picture_dir)
            file_path = month_dir / filename
            
            # 保存图像
            image.save(file_path, 'PNG')
            
            self.logger.info(f"图像文件已保存: {file_path}")
            return str(file_path)
            
        except Exception as e:
            self.logger.error(f"保存图像文件失败: {e}")
            return None
    
    def save_text_and_image(self, text: str, image: Image.Image, base_name: Optional[str] = None) -> Tuple[Optional[str], Optional[str]]:
        """
        同时保存文本和图像文件
        
        Args:
            text: 文本内容
            image: 图像对象
            base_name: 基础文件名，如果为None则自动生成
            
        Returns:
            (文本文件路径, 图像文件路径)
        """
        try:
            # 生成基础文件名
            if base_name is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                base_name = timestamp
            
            # 保存文本文件（追加到月度文件）
            text_path = self.save_text_file(text)
            
            # 保存图像文件（单独文件）
            image_filename = f"screenshot_{base_name}.png"
            image_path = self.save_image_file(image, image_filename)
            
            return text_path, image_path
            
        except Exception as e:
            self.logger.error(f"同时保存文本和图像失败: {e}")
            return None, None
    
    def _get_text_directory(self) -> Path:
        """
        获取文本子目录
        
        Returns:
            文本目录路径
        """
        try:
            text_dir = self.base_path / "text"
            text_dir.mkdir(parents=True, exist_ok=True)
            return text_dir
            
        except Exception as e:
            self.logger.error(f"创建文本目录失败: {e}")
            return self.base_path
    
    def _get_picture_directory(self) -> Path:
        """
        获取图片子目录
        
        Returns:
            图片目录路径
        """
        try:
            picture_dir = self.base_path / "picture"
            picture_dir.mkdir(parents=True, exist_ok=True)
            return picture_dir
            
        except Exception as e:
            self.logger.error(f"创建图片目录失败: {e}")
            return self.base_path
    
    def _get_month_directory(self, base_dir: Optional[Path] = None) -> Path:
        """
        获取当前月份目录
        
        Args:
            base_dir: 基础目录，如果为None则使用base_path
            
        Returns:
            月份目录路径
        """
        try:
            if base_dir is None:
                base_dir = self.base_path
                
            # 创建年月目录结构
            year = datetime.now().year
            month = datetime.now().month
            month_dir = base_dir / str(year) / f"{month:02d}"
            
            # 确保目录存在
            month_dir.mkdir(parents=True, exist_ok=True)
            
            return month_dir
            
        except Exception as e:
            self.logger.error(f"创建月份目录失败: {e}")
            return base_dir if base_dir else self.base_path
    
    def get_file_list(self, year: Optional[int] = None, month: Optional[int] = None) -> list[str]:
        """
        获取文件列表
        
        Args:
            year: 年份，如果为None则获取所有年份
            month: 月份，如果为None则获取所有月份
            
        Returns:
            文件路径列表
        """
        try:
            files = []
            
            if year is not None and month is not None:
                # 获取指定年月
                month_dir = self.base_path / str(year) / f"{month:02d}"
                if month_dir.exists():
                    files.extend([str(f) for f in month_dir.iterdir() if f.is_file()])
            elif year is not None:
                # 获取指定年份
                year_dir = self.base_path / str(year)
                if year_dir.exists():
                    for month_dir in year_dir.iterdir():
                        if month_dir.is_dir():
                            files.extend([str(f) for f in month_dir.iterdir() if f.is_file()])
            else:
                # 获取所有文件
                for year_dir in self.base_path.iterdir():
                    if year_dir.is_dir():
                        for month_dir in year_dir.iterdir():
                            if month_dir.is_dir():
                                files.extend([str(f) for f in month_dir.iterdir() if f.is_file()])
            
            self.logger.info(f"找到{len(files)}个文件")
            return files
            
        except Exception as e:
            self.logger.error(f"获取文件列表失败: {e}")
            return []
    
    def delete_file(self, file_path: str) -> bool:
        """
        删除文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            是否删除成功
        """
        try:
            path = Path(file_path)
            if path.exists():
                path.unlink()
                self.logger.info(f"文件已删除: {file_path}")
                return True
            else:
                self.logger.warning(f"文件不存在: {file_path}")
                return False
                
        except Exception as e:
            self.logger.error(f"删除文件失败: {e}")
            return False
    
    def get_storage_info(self) -> dict:
        """
        获取存储信息
        
        Returns:
            存储信息字典
        """
        try:
            total_size = 0
            file_count = 0
            
            for file_path in self.get_file_list():
                path = Path(file_path)
                if path.exists():
                    total_size += path.stat().st_size
                    file_count += 1
            
            info = {
                'total_size': total_size,
                'total_size_mb': round(total_size / (1024 * 1024), 2),
                'file_count': file_count,
                'base_path': str(self.base_path)
            }
            
            self.logger.info(f"存储信息: {info}")
            return info
            
        except Exception as e:
            self.logger.error(f"获取存储信息失败: {e}")
            return {}
    
    def cleanup_old_files(self, days: int = 30) -> int:
        """
        清理旧文件
        
        Args:
            days: 保留天数
            
        Returns:
            删除的文件数量
        """
        try:
            from datetime import timedelta
            
            cutoff_date = datetime.now() - timedelta(days=days)
            deleted_count = 0
            
            for file_path in self.get_file_list():
                path = Path(file_path)
                if path.exists():
                    file_time = datetime.fromtimestamp(path.stat().st_mtime)
                    if file_time < cutoff_date:
                        if self.delete_file(file_path):
                            deleted_count += 1
            
            self.logger.info(f"清理了{deleted_count}个旧文件")
            return deleted_count
            
        except Exception as e:
            self.logger.error(f"清理旧文件失败: {e}")
            return 0
    
    def set_base_path(self, path: str) -> bool:
        """
        设置基础路径
        
        Args:
            path: 新的基础路径
            
        Returns:
            是否设置成功
        """
        try:
            new_path = Path(path)
            new_path.mkdir(parents=True, exist_ok=True)
            self.base_path = new_path
            self.logger.info(f"基础路径已设置为: {path}")
            return True
            
        except Exception as e:
            self.logger.error(f"设置基础路径失败: {e}")
            return False
