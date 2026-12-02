from Telas.ajuda import mostrar_ajuda
from Telas.login import mostrar_login 
from Telas.cadastro import mostrar_cadastro

import time

VERDE = "\033[92m"
RESET = "\033[0m"

AZUL = "\033[34m"
VERMELHO = "\033[91m"

usuarios = []

print()
print("Carregando", end=" ", flush=True)

for i in range(10):
    print("$", end="", flush=True)
    time.sleep(0.3)
print("\nSistema carregado com Sucesso!")

time.sleep(0.5)

while True:

    print(VERDE)
    print("================================")
    print("|           PyBank             |")
    print("|     Simples. Digital. Seu.   |")
    print("================================")
    print("|             MENU             |")
    print("|                              |")
    print("| 1 - Abra sua Conta           |")
    print("| 2 - Faça Login               |")
    print("| 3 - Ajuda                    |")
    print("| 0 - Sair do sistema          |")
    print("|                              |")
    print("================================")
    print(RESET)

    time.sleep(0.5)

    print(AZUL)
    opcao = input("Digite a opção desejada:")
    print(RESET)


       
    if opcao == "1":
        print(VERDE+"=====================================")
        print("|     Abrindo cadastro de conta...  |")
        print("=====================================" + RESET)
        time.sleep(1)
        mostrar_cadastro(usuarios)

    elif opcao == "2":
        print(VERDE+"=====================================")
        print("|     Abrindo tela de Login...      |")
        print("=====================================" + RESET)
        time.sleep(1)
        mostrar_login(usuarios)
    elif opcao == "3":
        print(VERDE+"=====================================")
        print("|     Abrindo tela de ajuda...      |")
        print("=====================================" + RESET)
        time.sleep(1)
        mostrar_ajuda()
       
    elif opcao == "0":
        print("Encerrando o PYBANK...")
        time.sleep(1)
        print(VERDE+"=====================================")
        print("|     ENCERRADO COM SUCESSO...      |")
        print("=====================================" + RESET)
        break

    else:
        print(VERMELHO+"=====================================")
        print("|  OPÇÃO INVÁLIDA! TENTE NOVAMENTE. |")
        print("=====================================" + RESET)
        time.sleep(1)