from calculadora import soma , divisao
import math

soma(80 , 54)
divisao(51, 3)





def raiz_quadrada(a):
    print(math.sqrt(a))

raiz_quadrada(16)


lista_de_jogos = ['Brawl stars' , 'Clash royale' , 'farcry 3' , 'COD' , 'sonic']

valor = 1
for item in lista_de_jogos:
    print(str(valor) + ' - ' + item)
    valor += 1