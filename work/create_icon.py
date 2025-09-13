#!/usr/bin/env python3
"""
创建程序图标

使用PIL创建一个简单的程序图标。
"""

from PIL import Image, ImageDraw, ImageFont
import os


def create_icon():
    """创建程序图标"""
    try:
        # 创建64x64的图像
        size = 64
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        # 绘制背景圆形
        margin = 4
        draw.ellipse([margin, margin, size-margin, size-margin], 
                    fill=(52, 152, 219, 255), outline=(41, 128, 185, 255), width=2)
        
        # 绘制相机图标（简化的）
        # 相机主体
        camera_x = size // 2
        camera_y = size // 2
        camera_size = 20
        
        # 相机机身
        draw.rectangle([camera_x - camera_size//2, camera_y - camera_size//2 + 5,
                       camera_x + camera_size//2, camera_y + camera_size//2], 
                      fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=1)
        
        # 镜头
        lens_size = 12
        draw.ellipse([camera_x - lens_size//2, camera_y - lens_size//2 - 2,
                     camera_x + lens_size//2, camera_y + lens_size//2 - 2], 
                    fill=(0, 0, 0, 255), outline=(255, 255, 255, 255), width=1)
        
        # 闪光灯
        flash_size = 4
        draw.rectangle([camera_x + camera_size//2 - 6, camera_y - camera_size//2 + 2,
                       camera_x + camera_size//2 - 2, camera_y - camera_size//2 + 6], 
                      fill=(255, 255, 0, 255))
        
        # 保存为ICO文件
        icon_path = "icon.ico"
        image.save(icon_path, format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
        
        print(f"✅ 程序图标已创建：{icon_path}")
        return True
        
    except Exception as e:
        print(f"❌ 创建图标失败：{e}")
        return False


if __name__ == "__main__":
    print("🎨 正在创建程序图标...")
    if create_icon():
        print("🎉 图标创建成功！")
    else:
        print("⚠️ 图标创建失败")
    
    input("\n按回车键退出...")


