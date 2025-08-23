
# so pega as top words

import re  # para arrumar expressoea regulares
from collections import Counter

texto = str(input("Texto: "))

texto = texto.lower()
words = re.findall(r'\w+', texto)
# o re.findall extrai as palavras, se colocar '\w'
# numeros se xolocar '\d+', do texto, e retorna uma lista bonitinhas
# w para palavras, e o + para tambem palavras seguidas
# d seria para numeros, o + seria para sefuidos tambem



frequencia = Counter(words)

top_words = frequencia.most_common(4)

print("\nAs TOPWORDS do Texto:")
print(f"\n{top_words}")


