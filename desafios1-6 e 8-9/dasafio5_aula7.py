
## Desafio 5

#1. Qual era o erro? 
# Na função buscar_produto() está indicando que se o nome do produto que o cliente buscar for *diferente* dos produtos dentro do estoque, o programa retornará o produto.

#2. Como você corrigiu? 
# Indiquei que o produto que o cliente buscar deve ser *igual* a algum produto que está dentro do estoque.

class Estoque:
    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, produto):
        self.produtos.append(produto)

    def buscar_produto(self, nome):
        for produto in self.produtos:
            if produto.nome.lower() == nome.lower():
                return produto
        return "Produto não encontrado"
    

#3. Por que sua solução é melhor? 
# Dessa forma será possível retornar o produto que o cliente busca, e caso o produto não exista retorna a mensagem "Produto não encontrado"