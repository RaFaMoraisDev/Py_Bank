import time
import random                      # gerar número e CVV do cartão
from datetime import date          # calcular a validade

AZUL = "\033[34m"
VERMELHO = "\033[91m"
VERDE = "\033[92m"
RESET = "\033[0m"


def _somente_numeros(valor):
    return "".join(caractere for caractere in valor if caractere.isdigit())



def _gerar_numero_cartao(usuarios):
    """Gera um número de 16 dígitos que ainda não pertença a outro cartão."""
    while True:
        # Prefixo fixo "5" (identifica a bandeira fictícia) + 15 dígitos aleatórios
        numero = "5" + "".join(str(random.randint(0, 9)) for _ in range(15))

        
        if not any(u.get("cartao", {}).get("numero") == numero for u in usuarios):
            return numero


def _gerar_validade():
    """Retorna a validade no formato MM/AA (5 anos a partir de hoje)."""
    hoje = date.today()
    ano = (hoje.year + 5) % 100  # pega só os 2 últimos dígitos do ano
    return "{:02d}/{:02d}".format(hoje.month, ano)


def _criar_cartao(nome, usuarios):
    """Cria o cartão que ficará anexado à conta do cliente."""
    return {
        "numero": _gerar_numero_cartao(usuarios),
        "validade": _gerar_validade(),
        "cvv": "{:03d}".format(random.randint(0, 999)),  # 3 dígitos, com zero à esquerda
        "titular": nome.upper(),   # nome impresso no cartão
        "bandeira": "PyCard",
        "tipo": "Débito",
    }


def _mostrar_cartao(cartao):
    """Exibe o cartão no terminal, no mesmo estilo das telas do PyBank."""
    
    numero = " ".join(cartao["numero"][i:i + 4] for i in range(0, 16, 4))

    print(VERDE)
    print("================================")
    print("|           PyBank             |")
    print("|        SEU NOVO CARTÃO       |")
    print("================================")
    print("| {:<28} |".format(cartao["bandeira"] + " " + cartao["tipo"]))
    print("|                              |")
    print("| {:<28} |".format(numero))
    print("|                              |")
    print("| {:<28} |".format("Validade: " + cartao["validade"] + "   CVV: " + cartao["cvv"]))
    print("| {:<28} |".format(cartao["titular"][:28]))  # corta nomes muito longos
    print("================================")
    print(RESET)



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

        
        cartao = _criar_cartao(nome, usuarios)

        usuarios.append({
            "nome": nome,
            "cpf": cpf,
            "email": email,
            "telefone": telefone,
            "senha": senha,
            "cartao": cartao,  #cartão anexado à conta do cliente
        })
        print(VERDE + "\\nConta cadastrada com sucesso!" + RESET)

        
        print("Parabéns! Seu cartão já foi gerado e vinculado à sua conta:")
        _mostrar_cartao(cartao)

        print("Agora você já pode acessar o PyBank pela opção Faça Login.")
        input("Pressione ENTER para voltar ao menu...")
        return