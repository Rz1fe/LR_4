print("Введите текст (пустая строка — конец ввода):")

lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

text = " ".join(lines).lower()

punctuation = ".,!?;:-()\"'"     
for char in punctuation:
    text = text.replace(char, "")

words = text.split()             

longest = words[0]
shortest = words[0]
for word in words:
    if len(word) > len(longest):
        longest = word
    if len(word) < len(shortest):
        shortest = word

avg_length = sum(len(w) for w in words) / len(words)

counts = {}                      
for word in words:
    counts[word] = counts.get(word, 0) + 1

top5 = sorted(counts.items(), key=lambda item: item[1], reverse=True)[:5]

print()
print(f"Самое длинное слово: {longest}")
print(f"Самое короткое слово: {shortest}")
print(f"Средняя длина: {round(avg_length, 1)}")
print(f"Топ-5 слов: {top5}")
