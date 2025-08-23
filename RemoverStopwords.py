# so tira as stop words
import re  # para arrumar expressoea regulares

import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords



texto = str(input("Texto: "))

texto = texto.lower()
words = re.findall(r'\w+', texto)
# words = texto.split(',.;: \n')
# tambem divide o texto, so que com base nesses 
# caracteres, remove eles 


# -----------------------
# COM LISTA PROPRIA AUTORAL:
# stop_words_pt = ['o', 'a', 'mas', 'porque', 'na', 'no', 'nos', 'de', 'do', 'da', 'de', 'com', 'ja', 'nas', 'ele', 'pode', 'eu', 'nunca', 'ela', 'quer', 'está', 'pode', 'não', 'é', 'disso', 'ser', 'e', 'isso', 'vai', 'ou', 'se', 'dar', 'que', 'em', 'nossa']


# -----------------------
# Usando uma Lista importada la em cima

stop_words_pt = stopwords.words('portuguese')



sem_stops =[]

for p in words:
    if p not in stop_words_pt:
        sem_stops.append(p)

print("\nTexto sem as STOPWORDS:")
print(f"\n{sem_stops}")


