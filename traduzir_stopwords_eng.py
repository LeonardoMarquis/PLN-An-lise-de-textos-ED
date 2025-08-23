#------ABERTURA DE ARQUIVO E GOOGLE TRANSLATE-----------------------
# funciona com dificuldade!
from deep_translator import GoogleTranslator


with open("stop_words_english.txt", "r", encoding="utf-8") as f:
    stop_words_en = [line.strip() for line in f if line.strip()]

stopwords_pt = []


for word in stop_words_en:
    try:
        word_pt = GoogleTranslator(source = 'en', target = 'pt', ).translate(word)
        stopwords_pt.append(word)
    
    except Exception as e:  # guarda essa Exception(erro, nome do erro) em uma variavel chamada 'e'
        print(f"\nOcorreu um erro! palavra: {word}\n{e}")



# salvar em novo arquivo traduzido

with open ("stop_words_portuguese.txt", "w", encoding="utf-8") as f:
    for word in stopwords_pt:
        f.write(word + "\n")


# a rede pode estar bloqueando o acesso ao GoogleTranslator por meio de um proxy ou firewall :/