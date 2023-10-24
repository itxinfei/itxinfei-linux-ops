from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import urllib
import pyautogui as pg

driver = webdriver.Chrome()  # 创建一个浏览器

driver.get("http://www.5nd.com/")  # 打开一个指定的网址

pic = driver.find_elements(By.XPATH, "//a[@class='__playcolor']")  # 根据class属性查找所有的a链接
# 注意这里是find_elements，表示查找多个元素
for one in pic:
    name = one.get_attribute("title")  # 获得查找到的元素的属性值
    one.click()  # 点击查到到的元素
    time.sleep(2)
    n = driver.window_handles  # 获取当前页句柄
    driver.switch_to.window(n[1])  # 切换到新窗口
    mp3 = driver.find_element(By.XPATH, "//audio[@preload='metadata']")  # 根据preload属性查找audio元素
    # 注意这里是find_element，表示查找单个元素
    sx = mp3.get_attribute("src")  # 获得src属性值，也就是下载的链接
    urllib.request.urlretrieve(sx, 'mp3/%s.mp3' % name)  # 下载指定的文件到mp3文件夹下

    pg.hotkey("ctrl", "w")  # 发送快捷键关闭窗口

    driver.switch_to.window(n[0])  # 切换到原窗口
    time.sleep(0.5)

driver.quit()  # 退出浏览器
