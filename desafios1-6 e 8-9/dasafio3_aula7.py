## Desafio 3

#1. Qual era o erro? 
# Falta colocar o 'self' no def __init__()

#2. Como você corrigiu? 
# Adicionando o self dentro da função

class Produto:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade

p1 = Produto("Mouse", 10)
print(p1.nome)

#3. Por que sua solução é melhor? 
# O self é necessário para referenciar a instância específica do objeto.