import pandas as pd
import jieba
from collections import Counter
from wordcloud import WordCloud
import matplotlib.pyplot as plt
data_filepath = 'demo.csv'
df = pd.read_csv(data_filepath, encoding='gbk')
