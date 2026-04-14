
## Desafio 2

#1. Qual era o erro? 
# A variável 'qtd' não está definida. 
# Além disso, o segundo print não funcionaria mesmo com a variável correta (quantidade) porque a função exige que a quantidade esteja em formato de string para funcionar.

#2. Como você corrigiu? 
# Alterando o segundo print para: print("Quantidade: " + str(quantidade))

nome = "Pizza"
quantidade = 10

print("Produto: " + nome)
print("Quantidade: " + str(quantidade))

#3. Por que sua solução é melhor? 
# Dessa forma seria uma forma válida para o programa ler e interpretar a função print()