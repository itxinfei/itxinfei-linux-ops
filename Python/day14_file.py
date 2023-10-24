# 读取文件
old_file = open('c://im-master-3.0.4.zip', 'rb')
new_file = open('c://im-master-3.0.4.zip.back', 'wb')
print(old_file)

while True:
    old_file_read = old_file.read(1024)
    if len(old_file_read) == 0:
        break

    new_file.write(old_file_read)