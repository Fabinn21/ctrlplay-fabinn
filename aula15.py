try:
    numero = int(input('digite um numero: '))

except ValueError:
    print('digite apenas numeros')

except Exception as e:
    print('Erro:' ,e)

else:
    print('O numero escolhido foi: ', numero)


import requests

resposta = requests.get('https://pokeapi.co/api/v2/pokemon/blaziken')

if resposta.status_code == 200:
    dados = resposta.json()
    print('nome:', dados['name'])
    print('altura:',dados['height'])

else:
    print('pokemon não encontrado')