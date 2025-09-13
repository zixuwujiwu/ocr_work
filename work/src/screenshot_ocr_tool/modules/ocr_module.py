"""
OCR识别模块

负责文字识别功能。
"""

import logging
from typing import Optional
from PIL import Image
import pytesseract
import os


class OCRModule:
    """OCR识别模块"""
    
    def __init__(self, tesseract_path: Optional[str] = None):
        """
        初始化OCR模块
        
        Args:
            tesseract_path: Tesseract可执行文件路径
        """
        self.logger = logging.getLogger(__name__)
        self.tesseract_path = tesseract_path
        
        # 设置Tesseract路径
        if self.tesseract_path:
            pytesseract.pytesseract.tesseract_cmd = self.tesseract_path
        else:
            # 尝试自动检测Tesseract路径
            self._auto_detect_tesseract()
    
    def _auto_detect_tesseract(self) -> None:
        """自动检测Tesseract路径"""
        possible_paths = [
            r"C:\Program Files\Tesseract-OCR\tesseract.exe",
            r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
            r"C:\Users\{}\AppData\Local\Tesseract-OCR\tesseract.exe".format(os.getenv('USERNAME', '')),
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                pytesseract.pytesseract.tesseract_cmd = path
                self.tesseract_path = path
                self.logger.info(f"找到Tesseract: {path}")
                return
        
        self.logger.warning("未找到Tesseract，请确保已安装并添加到PATH")
    
    def recognize_text(self, image: Image.Image, language: str = "chi_sim+eng") -> str:
        """
        识别图像中的文字
        
        Args:
            image: 输入图像
            language: 识别语言，默认为中英文
            
        Returns:
            识别出的文字
        """
        try:
            # 图像预处理
            processed_image = self._preprocess_image(image)
            
            # 执行OCR识别
            text = pytesseract.image_to_string(
                processed_image,
                lang=language,
                config='--psm 6'  # 假设统一的文本块
            )
            
            # 后处理
            cleaned_text = self._postprocess_text(text)
            
            self.logger.info(f"OCR识别完成，识别到{len(cleaned_text)}个字符")
            return cleaned_text
            
        except Exception as e:
            self.logger.error(f"OCR识别失败: {e}")
            raise
    
    def _preprocess_image(self, image: Image.Image) -> Image.Image:
        """
        图像预处理
        
        Args:
            image: 原始图像
            
        Returns:
            预处理后的图像
        """
        try:
            # 转换为灰度图
            if image.mode != 'L':
                image = image.convert('L')
            
            # 可以添加更多预处理步骤，如：
            # - 二值化
            # - 去噪
            # - 锐化
            # - 调整对比度等
            
            return image
            
        except Exception as e:
            self.logger.error(f"图像预处理失败: {e}")
            return image
    
    def _postprocess_text(self, text: str) -> str:
        """
        文本后处理
        
        Args:
            text: 原始识别文本
            
        Returns:
            处理后的文本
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
            
            return cleaned_text
            
        except Exception as e:
            self.logger.error(f"文本后处理失败: {e}")
            return text
    
    def get_available_languages(self) -> list[str]:
        """
        获取可用的识别语言
        
        Returns:
            可用语言列表
        """
        try:
            languages = pytesseract.get_languages()
            self.logger.info(f"可用语言: {languages}")
            return languages
            
        except Exception as e:
            self.logger.error(f"获取可用语言失败: {e}")
            return []
    
    def recognize_with_confidence(self, image: Image.Image, language: str = "chi_sim+eng") -> tuple[str, float]:
        """
        带置信度的文字识别
        
        Args:
            image: 输入图像
            language: 识别语言
            
        Returns:
            (识别文本, 平均置信度)
        """
        try:
            # 图像预处理
            processed_image = self._preprocess_image(image)
            
            # 获取详细识别结果
            data = pytesseract.image_to_data(
                processed_image,
                lang=language,
                output_type=pytesseract.Output.DICT
            )
            
            # 提取文本和置信度
            text_parts = []
            confidences = []
            
            for i in range(len(data['text'])):
                text = data['text'][i].strip()
                conf = int(data['conf'][i])
                
                if text and conf > 0:
                    text_parts.append(text)
                    confidences.append(conf)
            
            # 组合文本
            full_text = ' '.join(text_parts)
            cleaned_text = self._postprocess_text(full_text)
            
            # 计算平均置信度
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0
            
            self.logger.info(f"OCR识别完成，置信度: {avg_confidence:.2f}%")
            return cleaned_text, avg_confidence
            
        except Exception as e:
            self.logger.error(f"带置信度的OCR识别失败: {e}")
            raise
    
    def is_tesseract_available(self) -> bool:
        """
        检查Tesseract是否可用
        
        Returns:
            Tesseract是否可用
        """
        try:
            # 尝试获取版本信息
            version = pytesseract.get_tesseract_version()
            self.logger.info(f"Tesseract版本: {version}")
            return True
            
        except Exception as e:
            self.logger.error(f"Tesseract不可用: {e}")
            return False
    
    def set_tesseract_path(self, path: str) -> bool:
        """
        设置Tesseract路径
        
        Args:
            path: Tesseract可执行文件路径
            
        Returns:
            是否设置成功
        """
        try:
            if os.path.exists(path):
                pytesseract.pytesseract.tesseract_cmd = path
                self.tesseract_path = path
                self.logger.info(f"Tesseract路径已设置: {path}")
                return True
            else:
                self.logger.error(f"Tesseract路径不存在: {path}")
                return False
                
        except Exception as e:
            self.logger.error(f"设置Tesseract路径失败: {e}")
            return False








