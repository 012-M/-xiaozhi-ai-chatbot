#!/usr/bin/env python3
"""
小智 PWA 图标生成器
使用 Pillow 库生成简单的 PWA 图标
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_xiaozhi_icon(size):
    """创建小智的图标"""
    # 创建圆角矩形背景
    img = Image.new('RGBA', (size, size), (74, 144, 226, 255))  # 蓝色背景 #4A90E2
    draw = ImageDraw.Draw(img)

    # 绘制简单的机器人头像
    center = size // 2

    # 头部
    head_size = int(size * 0.6)
    head_margin = (size - head_size) // 2
    draw.ellipse(
        [head_margin, head_margin,
         head_margin + head_size, head_margin + head_size],
        fill=(255, 255, 255, 255)
    )

    # 眼睛
    eye_size = int(size * 0.08)
    eye_y = center - int(size * 0.05)
    eye_x_offset = int(size * 0.12)

    # 左眼
    draw.ellipse(
        [center - eye_x_offset - eye_size, eye_y - eye_size,
         center - eye_x_offset + eye_size, eye_y + eye_size],
        fill=(74, 144, 226, 255)
    )

    # 右眼
    draw.ellipse(
        [center + eye_x_offset - eye_size, eye_y - eye_size,
         center + eye_x_offset + eye_size, eye_y + eye_size],
        fill=(74, 144, 226, 255)
    )

    # 嘴巴（微笑）
    smile_y = center + int(size * 0.15)
    smile_width = int(size * 0.3)
    draw.arc(
        [center - smile_width, smile_y - smile_width//2,
         center + smile_width, smile_y + smile_width//2],
        start=0, end=180,
        fill=(74, 144, 226, 255),
        width=int(size * 0.04)
    )

    return img

def create_maskable_icon(size):
    """创建 maskable 图标（适应任何背景）"""
    # 创建圆形图标
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 白色圆形背景
    draw.ellipse(
        [0, 0, size, size],
        fill=(255, 255, 255, 255)
    )

    # 在圆圈中间绘制小智的头像
    xiaozhi = create_xiaozhi_icon(size)
    img.paste(xiaozhi, (0, 0), xiaozhi)

    return img

def generate_all_icons():
    """生成所有需要的图标尺寸"""
    sizes = [72, 96, 128, 144, 152, 192, 384, 512]
    icons_dir = os.path.dirname(os.path.abspath(__file__))

    print("🎨 开始生成小智 PWA 图标...")
    print(f"📁 保存目录: {icons_dir}\n")

    # 生成普通图标
    for size in sizes:
        print(f"📐 生成 {size}x{size} 图标...")
        icon = create_xiaozhi_icon(size)
        output_path = os.path.join(icons_dir, f"icon-{size}x{size}.png")
        icon.save(output_path, "PNG")
        print(f"   ✅ 已保存: icon-{size}x{size}.png")

    # 生成 maskable 图标
    print(f"\n📐 生成 maskable 512x512 图标...")
    maskable = create_maskable_icon(512)
    output_path = os.path.join(icons_dir, "maskable-icon-512x512.png")
    maskable.save(output_path, "PNG")
    print(f"   ✅ 已保存: maskable-icon-512x512.png")

    # 生成 favicon
    print(f"\n📐 生成 favicon...")
    favicon = create_xiaozhi_icon(32)
    favicon_path = os.path.join(icons_dir, "..", "favicon.ico")
    favicon.save(favicon_path, "ICO")
    print(f"   ✅ 已保存: favicon.ico")

    print("\n🎉 所有图标生成完成！")
    print(f"📂 共生成 {len(sizes) + 2} 个图标文件")

if __name__ == "__main__":
    generate_all_icons()
