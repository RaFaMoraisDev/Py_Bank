import time

AZUL = "\033[34m"
VERMELHO = "\033[91m"
VERDE = "\033[92m"
RESET = "\033[0m"


def mostrar_login(usuarios):
    """Exibe a tela de login e valida os dados cadastrados nesta execução."""

    while True:
        print(VERDE)
        print("================================")
        print("|           PyBank             |")
        print("|      Simples. Digital. Seu.  |")
        print("================================")
        print("|          FAÇA LOGIN          |")
        print("|                              |")
        print("| Informe seu e-mail e senha.  |")
        print("| 0 - Voltar ao menu           |")
        print("================================")
        print(RESET)

        email = input(AZUL + "E-mail: " + RESET).strip().lower()
        if email == "0":
            print("\\nVoltando ao menu principal...")
            time.sleep(0.5)
            return

        senha = input(AZUL + "Senha: " + RESET)

        usuario = next(
            (u for u in usuarios if u["email"] == email and u["senha"] == senha),
            None
        )

        if usuario:
            print(VERDE + "\\nLogin realizado com sucesso!" + RESET)
            print("Bem-vindo(a), {}!".format(usuario["nome"]))
            input("Pressione ENTER para voltar ao menu...")
            return

        print(VERMELHO + "\\nE-mail ou senha incorretos." + RESET)
        if input("Tentar novamente? (s/n): ").strip().lower() != "s":
            return


