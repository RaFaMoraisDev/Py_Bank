import time

AZUL = "\033[34m"
VERMELHO = "\033[91m"
VERDE = "\033[92m"
RESET = "\033[0m"


def _somente_numeros(valor):
    return "".join(caractere for caractere in valor if caractere.isdigit())


def mostrar_cadastro(usuarios):
    """Exibe o cadastro e adiciona o usuário à lista em memória."""

    while True:
        print(VERDE)
        print("================================")
        print("|           PyBank             |")
        print("|      Simples. Digital. Seu.  |")
        print("================================")
        print("|        ABRA SUA CONTA        |")
        print("|                              |")
        print("| Preencha seus dados abaixo.  |")
        print("| 0 - Voltar ao menu           |")
        print("================================")
        print(RESET)

        nome = input(AZUL + "Nome completo: " + RESET).strip()
        if nome == "0":
            print("\\nVoltando ao menu principal...")
            time.sleep(0.5)
            return

        cpf = _somente_numeros(input(AZUL + "CPF (somente números ou com pontuação): " + RESET))
        email = input(AZUL + "E-mail: " + RESET).strip().lower()
        telefone = _somente_numeros(input(AZUL + "Telefone com DDD: " + RESET))
        senha = input(AZUL + "Crie uma senha (mínimo 6 caracteres): " + RESET)
        confirmar_senha = input(AZUL + "Confirme sua senha: " + RESET)

        erros = []
        if len(nome.split()) < 2:
            erros.append("Informe nome e sobrenome.")
        if len(cpf) != 11:
            erros.append("O CPF deve conter 11 números.")
        if "@" not in email or "." not in email.split("@")[-1]:
            erros.append("Informe um e-mail válido.")
        if len(telefone) < 10 or len(telefone) > 11:
            erros.append("O telefone deve conter DDD e 8 ou 9 dígitos.")
        if len(senha) < 6:
            erros.append("A senha deve ter pelo menos 6 caracteres.")
        if senha != confirmar_senha:
            erros.append("As senhas não coincidem.")
        if any(u["email"] == email for u in usuarios):
            erros.append("Já existe uma conta cadastrada com esse e-mail.")
        if any(u["cpf"] == cpf for u in usuarios):
            erros.append("Já existe uma conta cadastrada com esse CPF.")

        if erros:
            print(VERMELHO + "\\nNão foi possível concluir o cadastro:" + RESET)
            for erro in erros:
                print(VERMELHO + "- " + erro + RESET)
            if input("\\nDeseja tentar novamente? (s/n): ").strip().lower() != "s":
                return
            continue

        usuarios.append({
            "nome": nome,
            "cpf": cpf,
            "email": email,
            "telefone": telefone,
            "senha": senha,
        })
        print(VERDE + "\\nConta cadastrada com sucesso!" + RESET)
        print("Agora você já pode acessar o PyBank pela opção Faça Login.")
        input("Pressione ENTER para voltar ao menu...")
        return
