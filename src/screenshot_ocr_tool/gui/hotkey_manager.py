"""
快捷键管理器

负责全局快捷键的注册和管理。
"""

import logging
import keyboard
from typing import Optional, Callable, Dict, List


class HotkeyManager:
    """快捷键管理器"""
    
    def __init__(self):
        """初始化快捷键管理器"""
        self.logger = logging.getLogger(__name__)
        self.registered_hotkeys: Dict[str, Callable] = {}
        self.is_enabled = True
    
    def register_hotkey(self, hotkey: str, callback: Callable) -> bool:
        """
        注册快捷键
        
        Args:
            hotkey: 快捷键字符串，如 "ctrl+shift+s"
            callback: 回调函数
            
        Returns:
            是否注册成功
        """
        try:
            if not self.is_enabled:
                self.logger.warning("快捷键管理器已禁用")
                return False
            
            # 检查快捷键是否已注册
            if hotkey in self.registered_hotkeys:
                self.logger.warning(f"快捷键已注册: {hotkey}")
                return False
            
            # 注册快捷键
            keyboard.add_hotkey(hotkey, callback)
            self.registered_hotkeys[hotkey] = callback
            
            self.logger.info(f"快捷键已注册: {hotkey}")
            return True
            
        except Exception as e:
            self.logger.error(f"注册快捷键失败: {e}")
            return False
    
    def unregister_hotkey(self, hotkey: str) -> bool:
        """
        取消注册快捷键
        
        Args:
            hotkey: 快捷键字符串
            
        Returns:
            是否取消注册成功
        """
        try:
            if hotkey not in self.registered_hotkeys:
                self.logger.warning(f"快捷键未注册: {hotkey}")
                return False
            
            # 取消注册快捷键
            keyboard.remove_hotkey(hotkey)
            del self.registered_hotkeys[hotkey]
            
            self.logger.info(f"快捷键已取消注册: {hotkey}")
            return True
            
        except Exception as e:
            self.logger.error(f"取消注册快捷键失败: {e}")
            return False
    
    def update_hotkey(self, old_hotkey: str, new_hotkey: str, callback: Callable) -> bool:
        """
        更新快捷键
        
        Args:
            old_hotkey: 旧的快捷键
            new_hotkey: 新的快捷键
            callback: 回调函数
            
        Returns:
            是否更新成功
        """
        try:
            # 取消注册旧快捷键
            if old_hotkey in self.registered_hotkeys:
                self.unregister_hotkey(old_hotkey)
            
            # 注册新快捷键
            return self.register_hotkey(new_hotkey, callback)
            
        except Exception as e:
            self.logger.error(f"更新快捷键失败: {e}")
            return False
    
    def clear_all_hotkeys(self) -> None:
        """清除所有快捷键"""
        try:
            keyboard.unhook_all_hotkeys()
            self.registered_hotkeys.clear()
            self.logger.info("所有快捷键已清除")
            
        except Exception as e:
            self.logger.error(f"清除所有快捷键失败: {e}")
    
    def get_registered_hotkeys(self) -> List[str]:
        """
        获取已注册的快捷键列表
        
        Returns:
            快捷键列表
        """
        return list(self.registered_hotkeys.keys())
    
    def is_hotkey_registered(self, hotkey: str) -> bool:
        """
        检查快捷键是否已注册
        
        Args:
            hotkey: 快捷键字符串
            
        Returns:
            是否已注册
        """
        return hotkey in self.registered_hotkeys
    
    def validate_hotkey(self, hotkey: str) -> tuple[bool, str]:
        """
        验证快捷键格式
        
        Args:
            hotkey: 快捷键字符串
            
        Returns:
            (是否有效, 错误信息)
        """
        try:
            if not hotkey or not hotkey.strip():
                return False, "快捷键不能为空"
            
            hotkey = hotkey.strip().lower()
            
            # 检查是否包含有效的修饰键
            valid_modifiers = ['ctrl', 'alt', 'shift', 'win']
            has_modifier = any(mod in hotkey for mod in valid_modifiers)
            
            if not has_modifier:
                return False, "快捷键必须包含修饰键 (ctrl, alt, shift, win)"
            
            # 检查是否包含主键
            parts = hotkey.split('+')
            if len(parts) < 2:
                return False, "快捷键格式不正确，应为: 修饰键+主键"
            
            # 检查主键是否有效
            main_key = parts[-1].strip()
            if not main_key or len(main_key) != 1:
                return False, "主键必须是单个字符"
            
            # 尝试解析快捷键
            try:
                keyboard.parse_hotkey(hotkey)
                return True, ""
            except Exception as e:
                return False, f"快捷键格式错误: {e}"
                
        except Exception as e:
            return False, f"验证快捷键失败: {e}"
    
    def format_hotkey(self, hotkey: str) -> str:
        """
        格式化快捷键显示
        
        Args:
            hotkey: 快捷键字符串
            
        Returns:
            格式化后的快捷键字符串
        """
        try:
            if not hotkey:
                return ""
            
            # 转换为标准格式
            hotkey = hotkey.strip().lower()
            
            # 替换修饰键名称
            replacements = {
                'ctrl': 'Ctrl',
                'alt': 'Alt',
                'shift': 'Shift',
                'win': 'Win'
            }
            
            for old, new in replacements.items():
                hotkey = hotkey.replace(old, new)
            
            # 首字母大写
            parts = hotkey.split('+')
            formatted_parts = []
            
            for part in parts:
                part = part.strip()
                if part in ['Ctrl', 'Alt', 'Shift', 'Win']:
                    formatted_parts.append(part)
                else:
                    formatted_parts.append(part.upper())
            
            return '+'.join(formatted_parts)
            
        except Exception as e:
            self.logger.error(f"格式化快捷键失败: {e}")
            return hotkey
    
    def enable(self) -> None:
        """启用快捷键管理器"""
        self.is_enabled = True
        self.logger.info("快捷键管理器已启用")
    
    def disable(self) -> None:
        """禁用快捷键管理器"""
        self.is_enabled = False
        self.clear_all_hotkeys()
        self.logger.info("快捷键管理器已禁用")
    
    def get_hotkey_conflicts(self, hotkey: str) -> List[str]:
        """
        获取快捷键冲突
        
        Args:
            hotkey: 要检查的快捷键
            
        Returns:
            冲突的快捷键列表
        """
        try:
            conflicts = []
            
            # 检查是否与已注册的快捷键冲突
            if hotkey in self.registered_hotkeys:
                conflicts.append(hotkey)
            
            # 这里可以添加更多冲突检查逻辑
            # 例如检查系统快捷键、其他应用程序的快捷键等
            
            return conflicts
            
        except Exception as e:
            self.logger.error(f"检查快捷键冲突失败: {e}")
            return []
    
    def is_hotkey_available(self, hotkey: str) -> bool:
        """
        检查快捷键是否可用
        
        Args:
            hotkey: 快捷键字符串
            
        Returns:
            是否可用
        """
        try:
            # 验证格式
            is_valid, _ = self.validate_hotkey(hotkey)
            if not is_valid:
                return False
            
            # 检查冲突
            conflicts = self.get_hotkey_conflicts(hotkey)
            return len(conflicts) == 0
            
        except Exception as e:
            self.logger.error(f"检查快捷键可用性失败: {e}")
            return False








