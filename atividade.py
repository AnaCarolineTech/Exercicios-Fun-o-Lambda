from functools import reduce

# 1) Dobro dos números
numeros = [1, 2, 3, 4, 5]
dobro = list(map(lambda x: x * 2, numeros))
print(dobro)   # [2, 4, 6, 8, 10]

# 2) Filtrar pares
nums = [10, 15, 20, 25, 30]
pares = list(filter(lambda x: x % 2 == 0, nums))
print(pares)   # [10, 20, 30]

# 3) Soma dos números
lista = [1, 2, 3, 4, 5]
soma = reduce(lambda x, y: x + y, lista)
print(soma)    # 15

# 4) Ordenar por tamanho da palavra
palavras = ["uva", "banana", "maçã", "laranja"]
ordenadas = sorted(palavras, key=lambda x: len(x))
print(ordenadas)   # ['uva', 'maçã', 'banana', 'laranja']

# 5) Primeira letra maiúscula
nomes = ["ana", "pedro", "maria"]
capitalizados = list(map(lambda x: x.capitalize(), nomes))
print(capitalizados)   # ['Ana', 'Pedro', 'Maria']

# 6) Produto dos números
valores = [2, 3, 4, 5]
produto = reduce(lambda x, y: x * y, valores)
print(produto)   # 120

# 7) Ordenar por último caractere
frutas = ["banana", "uva", "maçã", "laranja"]
ordenadas_ultimo = sorted(frutas, key=lambda x: x[-1])
print(ordenadas_ultimo)   # ['banana', 'maçã', 'uva', 'laranja']
