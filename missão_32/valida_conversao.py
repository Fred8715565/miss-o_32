try:
    numero = int(input("Digite um número: "))
except ValueError:
    print("Erro: Por favor, digite um número válido.")
else:
    print(f"Número digitado foi: {numero}")
finally:
    print("Programa finalizado.")