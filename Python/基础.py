# Python数据类型
a = 1
print(type(a))  # <class 'int'> -- 整数
b = 1.1
print(type(b))  # <class 'float'> -- 浮点型
c = True
print(type(c))  # <class 'bool'> -- 布尔
d = '12345'
print(type(d))  # <class 'str'> -- 字符串
e = [10, 20, 30]
print(type(e))  # <class 'list'> -- 列表
f = (10, 20, 30)
print(type(f))  # <class 'tuple'> -- 元组
h = {10, 20, 30}
print(type(h))  # <class 'set'> -- 集合
g = {'name': 'TOM', 'age': 20}
print(type(g))  # <class 'dict'> -- 字典

# 转义字符
# 格式化
name = "庞昭"
age = 22
ff = 3.14
print("我的名字%s,年龄%d" % (name, age))
print(f"我的名字{name},年龄{age}")
print("这是浮点数%f" % ff)
# 换行
print("这是我的\n名字")
# 制表位
print("这是\t制表位")
# print结束符
print("内容", end="====")
