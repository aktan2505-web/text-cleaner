import sys
import re

def clean_text(text):
# Убираем лишние пробелы
text = re.sub(r'[ \t]+', ' ', text)
# Убираем лишние пустые строки
text = re.sub(r'\n\s*\n', '\n\n', text)
return text.strip()

if name == "main":
if len(sys.argv) > 1:
with open(sys.argv[1], 'r', encoding='utf-8') as f:
content = f.read()
print(clean_text(content))
else:
print("Usage: python cleaner.py <file>")
