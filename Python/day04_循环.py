# 学习循环
# while

# s = int(input('请输入你的数字'))
# i = 1
# result = 0
# while i <= s:
#     result += i
#     i += 1
# print(result)

a = 0
while a < 100:
    a += 1
    if a == 50:
        # break
        continue
print(a)

str = 'pangzhao'
for i in str:
    print(i, end='')
