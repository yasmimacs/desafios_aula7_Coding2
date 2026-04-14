
## Desafio 8

#1. Qual era o erro? 
# A classe filha não está acessando corretamente as atribuições da classe pai.


#2. Como você corrigiu? Adicionei a função super() dentro da classe filha ProdutoDigital

class Produto:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade


class ProdutoDigital(Produto):
    def __init__(self, nome, quantidade, tamanho_arquivo):
        super().__init__(nome, quantidade)
        self.tamanho_arquivo = tamanho_arquivo


p1 = ProdutoDigital("Curso Python", 1, "500MB")
print(p1.nome)
print(p1.quantidade)
print(p1.tamanho_arquivo)

#3. Por que sua solução é melhor?
# A função super() é usada em herança de classes para chamar métodos da classe pai a partir de uma classe filha.