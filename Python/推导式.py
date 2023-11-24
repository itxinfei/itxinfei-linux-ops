names = ['Bob', 'Tom', 'alice', 'Jerry', 'Wendy', 'Smith']
new_name = [i for i in names if len(i) > 3]
print(new_name)

#
list = [1, 2, 3, 4, 5]
next1 = next(iter(list))
print(next1)
print('===================')

iterator = iter(list)
for i in iterator:
    print(i, end='')
