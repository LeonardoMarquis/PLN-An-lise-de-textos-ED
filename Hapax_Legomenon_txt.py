import re
from collections import Counter

import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords

stop_words_pt = stopwords.words('portuguese')
# ---------------------------------------


texto = str(input("\nTexto: "))
texto = texto.lower()

words = re.findall(r'\w+', texto)


words_clean = []

for w in words:
    if w not in stop_words_pt:
        words_clean.append(w)




frequecia = Counter(words_clean)    # o metodo Counter retorna um Dicionario, onde as chaves sao as palavras e os valores das chaves sao as
                                    #suas frequencias!
hapax_legomenon = {}

                            #aqui o i assume cada uma das chaves(palavras), e frequencia[i] = valor da chave i dentro do dicionario frequencia
for i in frequecia:
    if frequecia[i] < 2:            # se o valor da chave for menor que 2, no caso 1, ela se repete apenas 1 vez e pode ser chamada de 
                                    # hapax legomenon! e logo crio um novo dicionario com eleas dentro, a chave e o valor da chave!
        hapax_legomenon.update({i:frequecia[i]}) 

print("\nA Frequencia de cada palavra, sem as Stopwords:")
print(f"\n{frequecia}")

print("\nApenas as Hapax Legomenon:")
print(f"\n{hapax_legomenon}")