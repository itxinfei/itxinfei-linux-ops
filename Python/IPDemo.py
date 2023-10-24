import re
import ssl

import requests

ssl._create_default_https_context = ssl._create_unverified_context
url = 'https://ip.taobao.com/outGetIpInfo'
# 匹配 0.0.0.0-255.255.255.255的表达式
pattern = re.compile(r'(([1-9]?\d|1\d\d|2[0-4]\d|25[0-5])\.){3}([1-9]?\d|1\d\d|2[0-4]\d|25[0-5])')
try:
    myip = input('请输入查询的ip: ')
    if pattern.fullmatch(myip):
        data = {
            'ip': myip,
            'accessKey': 'alibaba-inc'
        }
        resp = requests.post(url=url, params=data)
        print('国家: ', re.search('"country":"(.*?)"', resp.text).group(1))
        print('区域：', re.search('"region":"(.*?)"', resp.text).group(1))
        print('城市: ', re.search('"city":"(.*?)"', resp.text).group(1))
    else:
        print('输入格式不正确')
except Exception as error:
    print(error)
