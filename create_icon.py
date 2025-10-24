"""
创建应用图标
运行此脚本会生成 icon.ico 文件，用于打包时的应用图标
"""
from PIL import Image, ImageDraw, ImageFont

def create_icon():
    """创建PDF工具箱图标"""
    # 创建不同尺寸的图标
    sizes = [16, 32, 48, 64, 128, 256]
    images = []
    
    for size in sizes:
        # 创建图像
        img = Image.new('RGB', (size, size), (255, 255, 255))
        draw = ImageDraw.Draw(img)
        
        # 绘制渐变背景
        color1 = (0, 122, 255)
        color2 = (88, 86, 214)
        
        for i in range(size):
            r = int(color1[0] + (color2[0] - color1[0]) * i / size)
            g = int(color1[1] + (color2[1] - color1[1]) * i / size)
            b = int(color1[2] + (color2[2] - color1[2]) * i / size)
            draw.line([(0, i), (size, i)], fill=(r, g, b))
        
        # 绘制白色圆角矩形
        margin = int(size * 0.15)
        rect_size = size - margin * 2
        
        # 绘制文档形状
        draw.rectangle(
            [(margin, margin), (size - margin, size - margin)],
            fill=(255, 255, 255),
            outline=None
        )
        
        # 绘制折角
        corner_size = int(size * 0.15)
        draw.polygon(
            [(size - margin - corner_size, margin),
             (size - margin, margin),
             (size - margin, margin + corner_size)],
            fill=(230, 230, 230)
        )
        
        # 绘制PDF文字（根据尺寸调整）
        if size >= 48:
            try:
                font_size = int(size * 0.25)
                # 尝试使用系统字体
                try:
                    font = ImageFont.truetype("arial.ttf", font_size)
                except:
                    font = ImageFont.load_default()
                
                text = "PDF"
                text_bbox = draw.textbbox((0, 0), text, font=font)
                text_width = text_bbox[2] - text_bbox[0]
                text_height = text_bbox[3] - text_bbox[1]
                
                text_x = (size - text_width) // 2
                text_y = (size - text_height) // 2
                
                draw.text((text_x, text_y), text, fill=color1, font=font)
            except:
                # 如果字体加载失败，绘制简单的矩形表示
                bar_width = int(size * 0.5)
                bar_height = int(size * 0.08)
                bar_x = (size - bar_width) // 2
                
                for i in range(3):
                    bar_y = margin + int(rect_size * 0.3) + i * int(size * 0.15)
                    draw.rectangle(
                        [(bar_x, bar_y), (bar_x + bar_width, bar_y + bar_height)],
                        fill=color1
                    )
        
        images.append(img)
    
    # 保存为ICO文件
    images[0].save('icon.ico', format='ICO', sizes=[(s, s) for s in sizes], append_images=images[1:])
    print("图标创建成功: icon.ico")

if __name__ == '__main__':
    create_icon()
