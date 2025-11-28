# class Porshe:
#     cor = 'preto'
#     ano = 2007
#     modelo = '911'
#     motor = 'F6'

#     def ligar(self):
#         print('O carro foi ligado')

#     def desligar(self):
#         print('O carro foi desligado')

# minha_porshe = Porshe()

# print(minha_porshe.modelo)
# print(minha_porshe.cor)

# minha_porshe.cor = 'Branco'

# print(minha_porshe.cor)

# minha_porshe.ligar()


# class Microsoft:

#     ano_que_foi_criada = 1975
#     dono = 'Bill Gates' 
#     empregados = 228000

#     def contratar(self):
#         print('Você foi contratado')

#     def demitir(self):
#         print('Você esta demitido')

# minha_empresa = Microsoft()

# print(minha_empresa.dono)
# print(minha_empresa.empregados)
# print(minha_empresa.ano_que_foi_criada)

# minha_empresa.demitir()

# class Andromeda:
#     estrelas = 'um trilhão'
#     distancia_da_vialactea = '220000 anos luz'
#     conhecida_como = 'Messier 31'

#     def puxar(self):
#         print('Você foi puxado pelo centro da galaxia')

#     def empurrar(self):
#         print('Você foi empurrado de tão feio que é')

# galaxia = Andromeda()

# print(galaxia.conhecida_como)
# print(galaxia.distancia_da_vialactea)
# print(galaxia.estrelas)

# galaxia.empurrar()

class Poder:
    def __init__(self, poder, força, area, distancia):
        self.poder = poder
        self.força = força
        self.area = area
        self.distancia = distancia
    def mostrar_poder(self):
        print(f'poder: {self.poder} | Força: {self.força} | area: {self.area} | distancia: {self.distancia}' )


poder1 = Poder('bafo de fogo' , '7/10' , '9/10' , '6/10')

poder1.mostrar_poder()







