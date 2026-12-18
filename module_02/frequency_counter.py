paragraph = """
Python is a powerful language and Python is easy to learn.
Python is used for data processing and machine learning.
Data is important and Python makes data processing easy.
Machine learning and data processing are important in MLOps.
"""

words = paragraph.lower().replace(".", "").split()
freq = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

most_frequent_words = dict(
    sorted(freq.items(), key=lambda item: item[1], reverse=True)[:5]
).keys()

print(f" Top 5 frequent words are {most_frequent_words}")
