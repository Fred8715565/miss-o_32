try:
    numero = int(input("Digite um número: "))
    resultado = 10 / numero
except ZeroDivisionError:
    print("Erro: não é possível dividir por zero.")
except ValueError:
    print("Erro: digite apenas números válidos.")
else:
    print(f"Número digitado: {numero}")
    print(f"Resultado da divisão: {resultado}")
finally:
    print("Programa finalizado.")