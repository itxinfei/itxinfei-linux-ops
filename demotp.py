from PIL import Image, ImageDraw, ImageFont
import pytesseract

def modify_image_time(input_image_path, output_image_path, new_time):
    # 打开图片
    image = Image.open(input_image_path)
    draw = ImageDraw.Draw(image)

    # 设置字体和大小
    font = ImageFont.truetype("D:\\DingTalk JinBuTi.ttf", 20)

    # 识别时间水印
    time_text = pytesseract.image_to_string(image, lang='eng', config='--psm 6')
    print("原始时间水印：", time_text)

    # 在图片上添加新的服务时间
    draw.text((x, y), new_time, font=font, fill=(255, 255, 255))

    # 保存修改后的图片
    image.save(output_image_path)

# 示例用法
input_image_path = "D:\\test.jpg"
output_image_path = "D:\\modified_test.jpg"
new_time = "2024-09-14 15:32"
modify_image_time(input_image_path, output_image_path, new_time)