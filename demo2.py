import os
import requests

# 假设网站的URL是http://example.com/
base_url = "https://docs.qq.com/doc/p/0cca1f341c1aeb9e633784d3169b9e0f0eb5b094?dver=3.0.27530519"

# 创建一个存放PDF的文件夹
pdf_folder = "pdfs"
if not os.path.exists(pdf_folder):
    os.makedirs(pdf_folder)

# 循环1000次，假设每个页面的URL是http://example.com/page1, http://example.com/page2, 等等
for i in range(1, 1001):
    url = f"{base_url}page{i}"
    response = requests.get(url)

    # 确保网页请求成功
    if response.status_code == 200:
        pdf_path = os.path.join(pdf_folder, f"page{i}.pdf")
        wkhtmltopdf_cmd = f"wkhtmltopdf --quiet {url} {pdf_path}"

        # 执行wkhtmltopdf命令
        os.system(wkhtmltopdf_cmd)