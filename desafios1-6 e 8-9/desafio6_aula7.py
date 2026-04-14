
## Desafio 6

#1. Qual era o erro?
# Da forma que está escrita, a função de atualizar_quantidade() permite atualizar a quantidade do produto para números negativos.

#2. Como você corrigiu? 
# Adicionei mais uma condição a função que só irá permitir a atualização da quantidade caso a nova quantidade seja maior que 0 (zero).

class Produto:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade


class Estoque:
    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, produto):
        self.produtos.append(produto)

    def atualizar_quantidade(self, nome, nova_quantidade):
        for produto in self.produtos:
            if produto.nome.lower() == nome.lower() and nova_quantidade > 0:
                produto.quantidade = nova_quantidade
                return "Quantidade atualizada"
        return "Produto não encontrado ou nova quantidade é inválida"


p1 = Produto("Pizza", 10)
estoque = Estoque()
estoque.adicionar_produto(p1)

print(estoque.atualizar_quantidade("Pizza", -5))
print(p1.quantidade)

#3. Por que sua solução é melhor? 
# Dessa forma o sistema não irá permitir quantidades inválidas 