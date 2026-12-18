def sentance_analyzer(sentence):
    words = sentence.split()

    max_word = None
    max_length = 0
    for word in words:
        if len(word) > max_length:
            max_word, max_length = word, len(word)

    return len(words), len(set(words)), max_word


sentence = " Hi welcome to the Second module in the Python Training"
total, unique, largest_word = sentance_analyzer(sentence)
print(f" Total number of words are {total}")

print(f" Number of unique words are {unique}")

print(f"Biggest word is {largest_word}")
