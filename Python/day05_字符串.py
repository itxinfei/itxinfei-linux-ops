# 字符串
a = 'pangzhaopangzhaopangzhaopangzhaopangzhaopangzhaopangzhaopangzhaopangzhaopangzhao'
print(type(a))

# 字符串切片
print(a[1: 4])
print(a[::-1])

print(a.find('an'))

# 统计字符串出现的次数
print(a.count('pangzhao'))
print(a.replace('z', 's', 10))
print(a.split('o', 10))

# 定义函数
