with open("module_05/input_01.txt", "r", encoding="utf-8") as file:
    content = file.read()
words = content.lower().replace(",", "").replace(".", "").replace("?", "").split()
freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1
sorted_words = sorted(freq.items(), key=lambda item: item[1], reverse=True)


with open("module_05/output_01.txt", "w", encoding="utf-8") as file:
    for word,count in sorted_words:
        file.write(f"{word}: {count}\n")

    