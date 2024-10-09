import pytesseract
from PIL import Image, ImageDraw, ImageFont


# 确保Tesseract安装正确，指定路径
# pytesseract.pytesseract.tesseract_cmd = r'路径到tesseract.exe'

def extract_text(image_path):
    # 打开图片
    img = Image.open(image_path)

    # 使用Tesseract进行OCR识别
    text = pytesseract.image_to_string(img, lang='chi_sim')  # 中文识别
    return text


def modify_watermark(image_path, new_text, position, font_path):
    # 打开图片
    img = Image.open(image_path)

    # 创建绘图对象
    draw = ImageDraw.Draw(img)

    # 加载字体
    font = ImageFont.truetype(font_path, 30)

    # 覆盖原有水印
    draw.rectangle([position[0], position[1], position[0] + 300, position[1] + 50], fill=(0, 0, 0))

    # 绘制新的水印
    draw.text(position, new_text, font=font, fill=(255, 255, 255))

    # 保存图片
    modified_image_path = "modified_image.jpg"
    img.save(modified_image_path)
    return modified_image_path


# 测试流程
image_path = 'test.jpg'  # 你的图片路径
font_path = 'DingTalk JinBuTi.ttf'  # 你的字体路径

# 1. 提取图片中的水印文本
text = extract_text(image_path)
print("识别的文本：\n", text)

# 2. 用户选择需要修改的文本部分 (假设用户想修改服务时间)
# 可以通过 GUI 或 CLI 让用户输入新的文本，例如通过 input() 方法：
new_time = input("请输入新的服务时间（格式：YYYY-MM-DD HH:MM）：")

# 3. 根据提取的文本和位置修改服务时间部分 (位置需要手动调整或通过自动化方式确定)
# 比如服务时间的位置可能是固定的
time_position = (280, 850)  # 根据原图确定位置

# 4. 修改水印并保存
result_image = modify_watermark(image_path, new_time, time_position, font_path)
print("修改后的图片已保存：", result_image)