import pandas as pd

# 假设CSV文件中有'City', 'AQI', 'Other_Column1', 'Other_Column2'等列，其中可能有缺失值
data_filepath = 'air_quality(utf-8).csv'

# 1. CSV文件读取
df = pd.read_csv(data_filepath)

# 显示数据前几行以确认加载成功
print(df.head())

# 2. 填补缺失值（这里假设所有数值列都可能有缺失值，且用各列平均值填充）
for column in df.select_dtypes(include='number').columns:
    df[column] = df[column].fillna(df[column].mean())

# 或者，使用特定方法填补缺失值，例如使用ffill或bfill方法
# df.fillna(method='ffill', inplace=True)

# 3. 利用DataFrame广播特性（例如，增加一个常数到所有数值列）
constant_value = 5
for numeric_column in df.select_dtypes(include='number').columns:
    df[numeric_column] += constant_value

# 确保City列存在并为字符串类型以便进行groupby操作
if '城市' in df.columns and df['城市'].dtype == 'object':
    # 4. 使用groupby方法统计各个城市的空气质量指数均值、最大值和最小值
    grouped_data = df.groupby('城市')['AQI'].agg(['mean', 'max', 'min'])

    print("\n各城市空气质量指数统计：")
    print(grouped_data)
else:
    print("数据集中未找到名为'City'的列，无法按城市进行分组统计")