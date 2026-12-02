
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
        print("|      CENTRAL DE AJUDA        |")
        print("|                              |")
        print("| 1 - Como abrir uma conta?    |")
        print("| 2 - Como fazer login?        |")
        print("| 3 - Como utilizar o sistema? |")
        print("| 0 - Voltar ao menu           |")
        print("================================")
        print(RESET)

        opcao = input(AZUL + "Digite a opção desejada: " + RESET)

        if opcao == "1":
            time.sleep(1)
            print()
            print(VERDE+"=========================================")
            print("|                                       |")
            print("|       Como abrir uma conta?           |")
            print("|                                       |")
            print("| No Menu Inicial escolha a opção 1, em |")
            print("| seguida siga os passos.               |")
            print("|                                       |")
            print("=========================================" + RESET)
            print()
            input("Pressione ENTER para continuar...")

        elif opcao == "2":
            time.sleep(1)
            print()
            print(VERDE+"=========================================")
            print("|                                       |")
            print("|          Como fazer login?            |")
            print("|                                       |")
            print("| No Menu Inicial escolha a opção 2, em |")
            print("| seguida digite seu email e senha.     |")
            print("|                                       |")
            print("=========================================" + RESET)
            print()
            input("Pressione ENTER para continuar...")
            

        elif opcao == "3":
            time.sleep(1)
            print()
            print(VERDE+"=========================================")
            print("|                                       |")
            print("|          COMO ACESSAR O PYBANK        |")
            print("|                                       |")
            print("| 1. No menu inicial, selecione a opção |")
            print("|    2 - Fazer Login.                   |")
            print("|                                       |")
            print("| 2. Informe seu e-mail e sua senha     |")
            print("|    cadastrados no sistema.            |")
            print("|                                       |")
            print("| 3. Após a autenticação, você terá     |")
            print("|    acesso à sua conta.                |")
            print("|                                       |")
            print("========================================="+RESET)
            print()
            input("Pressione ENTER para voltar ao menu...")
            

        elif opcao == "0":
            print(VERDE+"=========================================")
            print("|                                       |")
            print("|       RETORNANDO AO MENU PRINCIPAL    |")
            print("|                                       |")
            print("|       Aguarde um instante             |")
            print("========================================="+RESET)
            print()

            print(VERDE + "Carregando", end="", flush=True)

            for i in range(3):
                time.sleep(0.6)
                print(".", end="", flush=True)

            print(RESET)

            return

        else:
            print(VERMELHO + "Opção inválida!" + RESET)
            time.sleep(1)
