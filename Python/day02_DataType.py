'''
格式化输出
'''
# print('请输入你的数字：')
# num = input()
# print('你输入的数字：', num)

'''
%s 字符串
%d 整数
%f 浮点数
'''
age = 18  # 年龄
name = 'TOM'  # 名字
weight = 75.5  # 体重
student_id = 1  # 学号
print('我的名字是%s' % name)
print('%s是我的名字' % name)

print('我的年龄是%d' % age)
print('我的年龄是%04d' % age)
print('%d是我的年龄' % age)

print('我的体重是%f' % weight)
print('我的体重是%.2f' % weight)
print(f'我的名字是\'{name}\'，我的年龄是{age}，我的体重是{weight}，我的学号是{student_id}')

'''
转义字符
\n ：换行
\t : 制表位，4个空格
'''
print('================================')
print('这是不是\n一行字')
print('这是制\t表位')

# 结束符
print('默认的print1111', end="\n")
print('默认的print2222', end="\t")  # 这里不会换行了
print('默认的print3333', end="\n")
#
# 数据类型
