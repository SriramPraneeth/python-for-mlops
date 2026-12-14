def word_frequency(paragraph):
    words = paragraph.split()

    cleaned_words = list(map(
        lambda word: word.lower().replace(".", "").replace(",", ""),
        words
    ))

    cleaned_words = list(filter(lambda word: word != "", cleaned_words))

    unique_words = set(cleaned_words)

    word_counts = map(
        lambda word: (word, cleaned_words.count(word)),
        unique_words
    )

    freq = dict(word_counts)

    print("Top 5 frequent words:",
          sorted(freq.items(), key=lambda item: item[1], reverse=True)[:5])

    return freq


paragraph = """
Python is a powerful language and Python is easy to learn.
Python is used for data processing and machine learning.
Data is important and Python makes data processing easy.
Machine learning and data processing are important in MLOps.
"""

word_frequency(paragraph)
