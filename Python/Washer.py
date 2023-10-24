#!/usr/bin/python3



class Washer():

    # 成员变量
    abc = 100

    def wash(self):
        # 局部变量
        bcd = 200
        print('洗衣服')
        print(self)
        print(f'局部变是{bcd}')

    def __str__(self):
        return '这是str函数'


washer = Washer()
washer.wash()
print(washer)