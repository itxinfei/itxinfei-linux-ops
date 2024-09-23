import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from html2text import html2text

# 指定ChromeDriver的路径
service = Service('D:/IDE/chromedriver.exe')

# 创建WebDriver
driver = webdriver.Chrome(service=service)

# 目标网页的URL
url = 'https://docs.qq.com/doc/p/0cca1f341c1aeb9e633784d3169b9e0f0eb5b094?dver=3.0.27530519'

# 打开网页
driver.get(url)

# 等待页面加载
time.sleep(5)

# 定位特定的页面容器元素
element_id = 'melo-page-container-view'
element = driver.find_element(By.CSS_SELECTOR, element_id)

# 获取特定元素的HTML内容
element_html = element.get_attribute('innerHTML')

# 将HTML内容转换为Markdown格式
markdown_content = html2text(element_html)

# 保存Markdown内容到本地文件
with open('output.md', 'w', encoding='utf-8') as md_file:
    md_file.write(markdown_content)

print("特定元素的内容已保存为Markdown文件。")

# 关闭WebDriver
driver.quit()