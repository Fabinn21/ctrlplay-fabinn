def apresentar_pessoa(nome = 'indefinido' , idade = 'indefinida' , cidade = 'indefinida'):
    print (' olá, meu nome é ' + nome + ',tenho '+ idade + ' anos e moro em ' + cidade)

nome = input('digite seu nome ') 

idade = input('digite a sua idade agora ')

cidade = input ('digite sua cidade ')

if nome == '':
    nome = 'indefinido'

if idade == '':
    idade = 'indefinida'

if cidade == '':
    cidade = 'indefinida'

apresentar_pessoa(nome, idade, cidade)

# aula 8

