from collections import Counter
import re 
import pandas as pd
import matplotlib.pyplot as plt
from docx import Document

doc = Document('lion.docx')
text = []
for paragraph in doc.paragraphs:
    text.append(paragraph.text)
text = ' '.join(text)

letters = {}
for char in text:
    if 'а' <= char <= 'я' or 'А' <= char <= 'Я':
        char = char.lower()
        letters[char] = letters.get(char, 0) + 1

plt.figure(figsize=(12, 6))
plt.bar(letters.keys(), letters.values())
plt.title('Статистика встречаемости букв в тексте')
plt.xlabel('Буквы', fontsize=12)
plt.ylabel('Количество встреч', fontsize=12)
plt.show()

words = re.findall(r'\b\w+\b', text.lower())
word_count = Counter(words)
total_words = sum(word_count.values())
df_words = pd.DataFrame(word_count.items(), columns=['Слово', 'Частота'])
df_words['Процент'] = (df_words['Частота'] / total_words) * 100
print(df_words)
output_file_words = 'word_frequency.csv'
df_words.to_csv(output_file_words, index=False, encoding='utf-8')
print(f'Результаты частоты слов сохранены в файл: {output_file_words}')