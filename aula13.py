# 1 - Herança

# classe base
#super classe

# class Animal:
#     def __init__(self, especie):
#         self.especie = especie

#         def comer(self):
#             print('comendo')

# class Gato(Animal):
#     def __init__(self):
#         super().__init__('felis catus')

#         tom = Gato()
#         tom.comer()

# class Cachorro(Animal):
#     def __init__(self):
#         super().__init__('Canis Lupus Familiaris')

# arthur = Cachorro()
# arthur.comer()



# 2 - abstração
#Representação de um objeto do mundo real.




# class Veiculo:
#     def __init__(self, veiculo):
#         self.veiculo = veiculo
#         print("Criamos o veiculo" , veiculo)
    
#     def ligar(self):
#         print('veiculo ligado')
#     def desligar(self):
#         print('Veiculo desligado')

# class Barco(Veiculo):
#     def __init__(self):
#         super().__init__('Maritimo')

# Yate = Barco()
# Yate.ligar()

# class Carro(Veiculo):
#     def __init__(self):
#         super().__init__('Terrestre')

# ferrari = Carro()
# ferrari.ligar()


class Conta_bancaria:
    def __init__(self, titular, saldo ,cpf , email, numero):
        self.__titular = titular
        self.__saldo = saldo
        self.__cpf = cpf
        self.__email = email
        self.__numero = numero
        def get_saldo(self):
            return self.__saldo
        def set_saldo(self, valor):
            self.__saldo += valor

fabio_conta = Conta_bancaria('Fábio', 100 , 1234567890123 , 'exemplo@gmail.com ', 00 122324234)




