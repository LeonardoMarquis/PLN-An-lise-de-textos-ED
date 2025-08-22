

# so tira as stop words

import re  # para arrumar expressoea regulares

texto = str(input("Texto: "))

texto = texto.lower()
stop_words = ['o', 'a', 'mas', 'porque', 'na', 'no', 'nos', 'de', 'do', 'da', 'de', 'com', 'ja', 'nas', 'ele', 'pode', 'eu', 'nunca', 'ela', 'quer', 'está', 'pode', 'não', 'é', 'disso', 'ser', 'e', 'isso', 'vai', 'ou', 'se', 'dar', 'que', 'em', 'nossa']


# words = texto.split(',.;: \n')
# tambem divide o texto, so que com base nesses 
# caracteres, remove eles 
words = re.findall(r'\w+', texto)


sem_stops =[]

for p in words:
    if p not in stop_words:
        sem_stops.append(p)

print(sem_stops)


