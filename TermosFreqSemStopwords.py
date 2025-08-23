import re
from collections import Counter

import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords

stop_words_pt = stopwords.words('portuguese')

#-----------------------------------------------
texto = str(input("\nTexto: "))
texto = texto.lower()

words  = re.findall(r'\w+', texto)


# abrir o traduzido pelo Google Translate para ler!
'''with open ("stop_words_portuguese.txt", "r", encoding="utf-8") as f:
    stop_words_pt = [line.strip() for line in f if line.strip()]'''

#----------------------------

sem_stops = []

for p in words:
    if p not in stop_words_pt:
        sem_stops.append(p)


frequencia = Counter(sem_stops)
top_words = frequencia.most_common(5)   # nao retorna um dicionario com chaves:valores
print("\nAs Topwords apos filtrar e remover as Stopwords:")
print(f"\n{top_words}")