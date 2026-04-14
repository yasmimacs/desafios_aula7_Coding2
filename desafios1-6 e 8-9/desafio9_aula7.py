
## Desafio 9

#1. Qual era o erro? A forma de apresentar está pouco organizada, sem distinção entre as classe filhas.


#2. Como você corrigiu? 
# Defini uma nova função para apresentar os produtos de forma mais organizada.
# Além disso alterei o for para utilizar a função de apresentar. 

class Produto:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade


class ProdutoPerecivel(Produto):
    def apresentar_produto(self):
        return f"Produto perecível: {self.nome} | Quantidade: {self.quantidade}"


class ProdutoDigital(Produto):
    def apresentar_produto(self):
        return f"Produto digital: {self.nome} | Quantidade: {self.quantidade}"


produtos = [
    ProdutoPerecivel("Leite", 5),
    ProdutoDigital("Curso", 1)
]

for p in produtos:
    print(p.apresentar_produto())
    
#3. Por que sua solução é melhor? A forma que escrevi fica mais organizado e dá para distinguir perfeitamente as classes filhas.