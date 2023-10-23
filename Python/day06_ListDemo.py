list = ['zhangsan', 'lisi', 'wangwu']

print(list.count('zhangsan'))
print(len(list))
print('lisi' in list)
print('lisi' not in list)

# 增加数据
# append
list.append('zhaoliu')
print(list)
# extend
list.extend('A')
print(list)
# insert
list.insert(2, 'pangzhao')
print(list)

# 删除数据
print('====================================')
# del删除数据
del list[0]
print(list)

# pop根据下标删除数据
del_list = list.pop(1)
print(del_list)


# 列表复制
print('列表复制')
name_list = [222,233,111]
name_list1 = name_list.copy()
print(name_list)
print(name_list1)