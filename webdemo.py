import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from PIL import Image
from io import BytesIO


# 指定ChromeDriver的路径
service = Service('D:/IDE/chromedriver.exe')
# 设置Selenium WebDriver
options = webdriver.ChromeOptions()
options.add_argument("--headless")  # 无头模式运行，不显示浏览器界面
driver = webdriver.Chrome(options=options)

# 打开目标网页
url = 'https://docs.qq.com/doc/p/0cca1f341c1aeb9e633784d3169b9e0f0eb5b094?dver=3.0.27530519'  # 替换为你想要截图的网页URL


# 打开网页
driver.get(url)

# 等待页面加载
time.sleep(5)

# 获取页面总高度
total_height = driver.execute_script("return document.body.scrollHeight")

# 设置每次滚动的高度，可以根据实际情况调整
scroll_height = 500

# 滚动并截图
images = []
while True:
    # 滚动到页面底部
    driver.execute_script(f"window.scrollTo(0, arguments[0]);", total_height)

    # 获取当前已滚动的高度
    current_height = driver.execute_script("return window.pageYOffset;")

    # 截图当前窗口
    screenshot = driver.get_screenshot_as_png()
    images.append(Image.open(BytesIO(screenshot)))

    # 如果滚动到底部，则退出循环
    if total_height - scroll_height <= current_height < total_height:
        break

    # 否则，继续滚动
    total_height -= scroll_height
    time.sleep(1)  # 等待页面加载

# 合并所有截图为一个图片
full_image = Image.new('RGB', (images[0].width, sum(img.height for img in images)))
y_offset = 0
for image in images:
    full_image.paste(image, (0, y_offset))
    y_offset += image.height

# 保存完整的图片
full_image.save('full_page_screenshot.png')

print("完整的网页截图已保存为 'full_page_screenshot.png'")

# 关闭WebDriver
driver.quit()