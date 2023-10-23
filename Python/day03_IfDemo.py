# if
# 体验if
'''
if True:
    print('条件成立就执行！！！')

print('最后执行的！')
'''

# if else
print('================================')
num = input('请输入月份')
yue = int(num)
if 1 <= yue <= 3:
    print('春季')
elif 4 <= yue <= 6:
    print('夏季')
elif 8 <= yue <= 10:
    print('秋季')
elif 11 <= yue <= 12:
    print('冬季')
else:
    print('你输入的月份有误！')
