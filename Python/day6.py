import pandas as pd
import jieba
from collections import Counter
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# 1. 读取电影评论数据（假设数据存储在csv文件中，且评论列名为'comments'）

data_filepath = 'demo.csv'
df = pd.read_csv(data_filepath, encoding='gbk')
# 2. 使用pandas操作：选取需要分析的评论文本列
comments = df['comments']

# 3. 中文分词：使用jieba进行分词
def segment_text(text):
    return ' '.join(jieba.cut(text))

df['segmented_comments'] = df['comments'].apply(segment_text)

# 4. 加载停用词表，并去除停用词
with open('stopword.txt', 'r', encoding='utf-8') as f:
    stopwords = set([line.strip() for line in f.readlines()])


def remove_stopwords(text):
    return ' '.join([word for word in text.split() if word not in stopwords])


df['processed_comments'] = df['segmented_comments'].apply(remove_stopwords)

# 5. 进行词频统计
counter = Counter()
for comment in df['processed_comments']:
    counter.update(comment.split())

# 6. 制作词云
wordcloud = WordCloud(font_path='huakang.ttc', background_color='white').generate_from_frequencies(counter)

# 7. 显示词云
plt.figure(figsize=(10, 8))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")
plt.title('电影评论词云图')
plt.show()