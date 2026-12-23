def somar(a, b):
    return a +b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

def main():
    while True:
        print("Escolha a operação:")
        print("1. Somar")
        print("2. Subtração")
        print("3. Multiplicação")
        print("4. Divisão")
        print("5. Sair")

        opcao = input("\nDigite um número (1/2/3/4/5): ")
        try:
            if opcao not in ['1', '2', '3', '4', '5']:
                print("Opção inválida. Por favor, escolha a opção de 1 a 5.")
                continue

            if opcao == '5':
                print("Saindo da calculadora. Até logo!")
                break

            num1 = float(input("Digite seu primeiro número: "))
            num2 = float(input("Digite seu segundo número: "))

            if opcao == '1':
              print(f"O resultado da soma é: {somar(num1, num2)}")

            elif opcao == '2':
                print(f"O resultado da subtração é: {subtrair(num1, num2)}")

            elif opcao == '3':
                print(f"O resultado da multiplicação é: {multiplicar(num1, num2)}")

            elif opcao == '4':
                print(f"O resultado da divisão é: {dividir(num1, num2):.2f}")

            else:
                 print("Opção inválida. Por favor, tente novamente.")

        except ValueError:
            print("Erro: Entrada inválida. Por favor, digite números válidos.")

        except ZeroDivisionError:
            print("Erro: Divisão por zero não é permitida. Por favor, tente novamente.")

main()