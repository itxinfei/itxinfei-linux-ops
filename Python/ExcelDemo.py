import xlrd

# Opening the file in binary mode.
# file_ = pto.OfficeFile(open('C:/Users/FH/Desktop/武汉截止10月19日蚂蚁账单.xlsx', 'rb'))
# Loading the password into the file object.
# file_.load_key(password="123")
# 读取Excel文件
# data = pd.read_excel('C:/Users/FH/Desktop/demo.xlsx')

# 打印DataFrame
# print(data)
data = xlrd.open_workbook('C:/Users/FH/Desktop/demo.xlsx')
print(data.sheet_names())
table = data.sheet_by_name('Sheet1')
print(table.row_slice(0))
