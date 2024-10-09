from PIL import Image, ImageDraw, ImageFont


def add_watermark_to_image(image_path, watermark_text, output_path):
    # 打开图片
    image = Image.open(image_path)

    # 创建一个可以在给定图像上绘图的对象
    draw = ImageDraw.Draw(image)

    # 使用默认字体（或指定字体路径）
    font = ImageFont.load_default()

    # 计算水印文字的尺寸
    text_width, text_height = draw.textsize(watermark_text, font)

    # 计算水印位置（左下角）
    x = image.width - text_width - 10  # 留出一些边距
    y = image.height - text_height - 10

    # 设置文字颜色和透明度（这里使用白色半透明）
    draw.text((x, y), watermark_text, fill=(255, 255, 255, 128), font=font)

    # 保存带有水印的图片
    image.save(output_path)


# 图片路径
image_path = 'E:\\test.jpg'  # 替换为你的图片路径
# 输出路径
output_path = 'E:\\watermarked_image.jpg'  # 替换为你希望保存的输出图片路径
# 水印文字
watermark_text = '服务人员：徐丹\n服务地点：湖北省咸宁市崇阳县白霓镇大塘村(公交站)\n服务时间：2024-08-14 15:32'

# 调用函数添加水印
add_watermark_to_image(image_path, watermark_text, output_path)