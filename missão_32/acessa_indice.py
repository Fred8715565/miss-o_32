nomes = []

for i in range(5):
    nome = input(f"Digite o {i+1}º nome: ")
    nomes.append(nome)

try:
    indice = int(input("Digite o índice que deseja acessar (0 a 4): "))
    print(nomes[indice])

except IndexError:
    print("Erro: índice não existe na lista.")

except ValueError:
    print("Erro: digite um número válido para o índice.")

else:
    print("Nome acessado com sucesso.")

finally:
    print("Programa finalizado.")