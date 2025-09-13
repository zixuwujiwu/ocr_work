"""
文本操作模块

负责文本的复制、保存等操作。
"""

import logging
import tkinter as tk
from tkinter import messagebox
from typing import Optional, Callable
import pyperclip
from datetime import datetime


class TextOperationModule:
    """文本操作模块"""
    
    def __init__(self):
        """初始化文本操作模块"""
        self.logger = logging.getLogger(__name__)
        self.save_callback: Optional[Callable] = None
    
    def copy_to_clipboard(self, text: str) -> bool:
        """
        复制文本到剪贴板
        
        Args:
            text: 要复制的文本
            
        Returns:
            是否复制成功
        """
        try:
            if not text.strip():
                self.logger.warning("文本为空，无法复制")
                return False
            
            pyperclip.copy(text)
            self.logger.info(f"文本已复制到剪贴板，长度: {len(text)}")
            return True
            
        except Exception as e:
            self.logger.error(f"复制到剪贴板失败: {e}")
            return False
    
    def get_clipboard_text(self) -> str:
        """
        获取剪贴板文本
        
        Returns:
            剪贴板中的文本
        """
        try:
            text = pyperclip.paste()
            self.logger.info(f"从剪贴板获取文本，长度: {len(text)}")
            return text
            
        except Exception as e:
            self.logger.error(f"获取剪贴板文本失败: {e}")
            return ""
    
    def save_text_to_file(self, text: str, file_path: str) -> bool:
        """
        保存文本到文件
        
        Args:
            text: 要保存的文本
            file_path: 文件路径
            
        Returns:
            是否保存成功
        """
        try:
            if not text.strip():
                self.logger.warning("文本为空，无法保存")
                return False
            
            # 确保目录存在
            import os
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            # 保存文件
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(text)
            
            self.logger.info(f"文本已保存到: {file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"保存文本到文件失败: {e}")
            return False
    
    def save_text_with_timestamp(self, text: str, base_path: str, prefix: str = "text") -> Optional[str]:
        """
        使用时间戳保存文本
        
        Args:
            text: 要保存的文本
            base_path: 基础路径
            prefix: 文件名前缀
            
        Returns:
            保存的文件路径，失败返回None
        """
        try:
            # 生成时间戳文件名
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{prefix}_{timestamp}.txt"
            file_path = os.path.join(base_path, filename)
            
            if self.save_text_to_file(text, file_path):
                return file_path
            else:
                return None
                
        except Exception as e:
            self.logger.error(f"使用时间戳保存文本失败: {e}")
            return None
    
    def format_text(self, text: str, format_type: str = "plain") -> str:
        """
        格式化文本
        
        Args:
            text: 原始文本
            format_type: 格式类型 (plain, markdown, html)
            
        Returns:
            格式化后的文本
        """
        try:
            if format_type == "plain":
                return text.strip()
            
            elif format_type == "markdown":
                # 简单的Markdown格式化
                lines = text.strip().split('\n')
                formatted_lines = []
                
                for line in lines:
                    line = line.strip()
                    if line:
                        # 检测是否为标题（简单规则）
                        if len(line) < 50 and not line.endswith('.'):
                            formatted_lines.append(f"## {line}")
                        else:
                            formatted_lines.append(line)
                
                return '\n\n'.join(formatted_lines)
            
            elif format_type == "html":
                # 简单的HTML格式化
                lines = text.strip().split('\n')
                formatted_lines = []
                
                for line in lines:
                    line = line.strip()
                    if line:
                        formatted_lines.append(f"<p>{line}</p>")
                
                return '\n'.join(formatted_lines)
            
            else:
                self.logger.warning(f"未知的格式类型: {format_type}")
                return text.strip()
                
        except Exception as e:
            self.logger.error(f"格式化文本失败: {e}")
            return text.strip()
    
    def clean_text(self, text: str) -> str:
        """
        清理文本
        
        Args:
            text: 原始文本
            
        Returns:
            清理后的文本
        """
        try:
            # 去除多余的空白字符
            lines = text.split('\n')
            cleaned_lines = []
            
            for line in lines:
                # 去除行首行尾空白
                line = line.strip()
                if line:  # 只保留非空行
                    cleaned_lines.append(line)
            
            # 重新组合文本
            cleaned_text = '\n'.join(cleaned_lines)
            
            # 去除多余的空行
            while '\n\n\n' in cleaned_text:
                cleaned_text = cleaned_text.replace('\n\n\n', '\n\n')
            
            return cleaned_text.strip()
            
        except Exception as e:
            self.logger.error(f"清理文本失败: {e}")
            return text.strip()
    
    def get_text_statistics(self, text: str) -> dict:
        """
        获取文本统计信息
        
        Args:
            text: 文本内容
            
        Returns:
            统计信息字典
        """
        try:
            stats = {
                'char_count': len(text),
                'char_count_no_spaces': len(text.replace(' ', '').replace('\n', '')),
                'line_count': len(text.split('\n')),
                'word_count': len(text.split()),
                'paragraph_count': len([p for p in text.split('\n\n') if p.strip()])
            }
            
            self.logger.info(f"文本统计: {stats}")
            return stats
            
        except Exception as e:
            self.logger.error(f"获取文本统计失败: {e}")
            return {}
    
    def validate_text(self, text: str) -> tuple[bool, str]:
        """
        验证文本
        
        Args:
            text: 要验证的文本
            
        Returns:
            (是否有效, 错误信息)
        """
        try:
            if not text:
                return False, "文本为空"
            
            if len(text.strip()) < 2:
                return False, "文本太短"
            
            if len(text) > 100000:  # 100KB限制
                return False, "文本太长"
            
            # 检查是否包含可打印字符
            printable_chars = sum(1 for c in text if c.isprintable() or c.isspace())
            if printable_chars < len(text) * 0.8:  # 至少80%是可打印字符
                return False, "文本包含过多不可打印字符"
            
            return True, ""
            
        except Exception as e:
            self.logger.error(f"验证文本失败: {e}")
            return False, f"验证失败: {e}"
    
    def set_save_callback(self, callback: Callable) -> None:
        """
        设置保存回调函数
        
        Args:
            callback: 保存回调函数
        """
        self.save_callback = callback
    
    def trigger_save(self, text: str) -> None:
        """
        触发保存操作
        
        Args:
            text: 要保存的文本
        """
        if self.save_callback:
            try:
                self.save_callback(text)
            except Exception as e:
                self.logger.error(f"保存回调执行失败: {e}")
        else:
            self.logger.warning("保存回调函数未设置")








