
## Desafio 4

#1. Qual era o erro? 
# A falta do self na definição da função mostrar_produtos()

#2. Como você corrigiu?
# Adicionando o self: 'def mostrar_dados(self):'

class Produto:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade

    def mostrar_dados(self):
        print(f"{self.nome} - {self.quantidade}")

p1 = Produto("Teclado", 5)
p1.mostrar_dados()


#3. Por que sua solução é melhor? 
# Dessa forma o programa entende que a função referencia a própria classe 