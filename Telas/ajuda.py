
import time

AZUL = "\033[34m"
VERMELHO = "\033[91m"
VERDE = "\033[92m"
RESET = "\033[0m"

def mostrar_ajuda():

    while True:

        print(VERDE)
        print("================================")
        print("|           PyBank             |")
        print("|      Simples. Digital. Seu.  |")
        print("================================")
        print("|        CENTRAL DE AJUDA      |")
        print("|                              |")
        print("| 1 - Como abrir uma conta?    |")
        print("| 2 - Como fazer login?        |")
        print("| 3 - Como utilizar o sistema? |")
        print("| 0 - Voltar ao menu           |")
        print("================================")
        print(RESET)

        opcao = input(AZUL + "Digite a opção desejada: " + RESET)

        if opcao == "1":
            print("\nAcesse a opção 1 no menu principal.")
            input("Pressione ENTER para continuar...")

        elif opcao == "2":
            print("\nAcesse a opção 2 para fazer login.")
            input("Pressione ENTER para continuar...")

        elif opcao == "3":
            print("\nUtilize as opções numéricas para navegar.")
            input("Pressione ENTER para continuar...")

        elif opcao == "0":
            print("\nVoltando ao menu principal...")
            time.sleep(1)
            break

        else:
            print(VERMELHO + "Opção inválida!" + RESET)
            time.sleep(1)
