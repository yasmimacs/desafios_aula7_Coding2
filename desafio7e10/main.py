
from services.estoque import executar_rota

print(executar_rota("/produtos", "POST", {"nome": "Pizza", "quantidade": 10}))
print(executar_rota("/produtos", "GET"))

print(executar_rota("/produtos", "POST", {"nome": "", "quantidade": 10}))
print(executar_rota("/produtos", "GET"))

#1. Qual era o erro? 
# Não existia a função get_produto_por_nome() dentro do executar rota.

#2. Como você corrigiu?
# Criei a função get_produto_por_nome(). Além disso, alterei a função adicionar_produtos para não permitir a inserção de dados vazios.

#3. Por que sua solução é melhor?
# Dessa forma foi permitido executar a rota de encontrar os produtos por nome. Também não permitir adicionar produtos inválidos