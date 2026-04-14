
from models.produtos import Produto

class Estoque:
    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, nome, quantidade):
        txt = len(nome)
        if txt <= 0:
            return "Erro: campo vazio!"
        if quantidade == "" or quantidade <= 0:
            return "Erro: campo vazio!"
        produto = Produto(nome, quantidade)
        self.produtos.append(produto)
        return "Produto adicionado"

    def listar_produtos(self):
        return [p.to_dict() for p in self.produtos]


estoque = Estoque()

def get_produtos():
    return estoque.listar_produtos()

def post_produto(nome, quantidade):
    return estoque.adicionar_produto(nome, quantidade)

def get_produto_por_nome(nome):
    return estoque.listar_produtos(nome)

def executar_rota(rota, metodo, dados=None):
    if rota == "/produtos" and metodo == "GET":
        return get_produtos()

    if rota == "/produtos" and metodo == "POST":
        return post_produto(dados["nome"], dados["quantidade"])
    
    if rota == "/produtos/buscar" and metodo == "GET":
        return estoque.get_produto_por_nome(dados["nome"])

    return "Rota não encontrada"