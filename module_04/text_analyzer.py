def text_analyzer(text):
    """
    For a given text analyze and return a dictionary of word count, character count, sentence count and average word length.
    Args: text (str): The text to analyze.
    Returns: dict: A dictionary containing text statistics.
    """
    words = (
        text.replace(".", "").replace("!", "").replace("?", "").replace(",", "").split()
    )
    word_count = len(words)
    char_count = len(text)
    sentence_count = len(text.split(".")) + text.count("?")
    avg_word_length = char_count / word_count if word_count > 0 else 0

    return {
        "word_count": word_count,
        "char_count": char_count,
        "sentence_count": sentence_count,
        "avg_word_length": round(avg_word_length, 2),
    }


text = "Python is easy to learn. Python is powerful. I love programming!"

print(text_analyzer(text))
