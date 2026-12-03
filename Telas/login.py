import time
import random
from datetime import date, datetime

AZUL = "\033[34m"
VERMELHO = "\033[91m"
VERDE = "\033[92m"
RESET = "\033[0m"

#Legenda das marcações nos comentários:
#função ou trecho criado nesta etapa
#trecho que já existia e foi modificado nesta etapa


def formatar_moeda(valor):
    """Formata um número no padrão brasileiro: R$ 1.000,00"""
    texto = "{:,.2f}".format(valor)
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return "R$ " + texto


def ler_valor(texto):
    """Converte o texto digitado em número. Retorna None se for inválido."""
    texto = texto.replace("R$", "").strip()
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    try:
        return round(float(texto), 2)
    except ValueError:
        return None


#gera cartão de Débito ou de Crédito
#(crédito nasce com limite de R$ 500,00)
def gerar_cartao(nome, tipo):
    hoje = date.today()
    cartao = {
        "numero": "5" + "".join(random.choices("0123456789", k=15)),
        "titular": nome.upper(),
        "validade": "{:02d}/{}".format(hoje.month, str(hoje.year + 5)[-2:]),
        "cvv": "".join(random.choices("0123456789", k=3)),
        "bandeira": "Mastercard",
        "tipo": tipo,
    }
    if tipo == "Crédito":
        cartao["limite"] = 500.0
        cartao["limite_usado"] = 0.0
    return cartao

def preparar_usuario(usuario):
    """Garante saldo inicial (R$ 1.000), cartões e extrato para o cliente."""
    usuario.setdefault("saldo", 1000.0)
    usuario.setdefault("extrato", [])
    if "cartoes" not in usuario:
        antigo = usuario.pop("cartao", None)
        usuario["cartoes"] = {
            "Débito": antigo if antigo else gerar_cartao(usuario["nome"], "Débito")
        }
        usuario["cartao_ativo"] = "Débito"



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
            time.sleep(0.8)
            mostrar_menu_logado(usuario, usuarios)
            return

        print(VERMELHO + "\\nE-mail ou senha incorretos." + RESET)
        if input("Tentar novamente? (s/n): ").strip().lower() != "s":
            return


def mostrar_menu_logado(usuario, usuarios):
    """Tela exibida após o login: saldo e opções do cliente."""

    preparar_usuario(usuario)

    while True:
        print(VERDE)
        print("Olá, {}!".format(usuario["nome"]))
        print("Seu saldo é: {}".format(formatar_moeda(usuario["saldo"])))
        print("================================")
        print("|           PY BANK            |")
        print("|    Digital. Simples. Seu.    |")
        print("================================")
        print("|     Escolha uma opção:       |")
        print("|                              |")
        print("| 1 - Consultar Cartão         |")
        print("| 2 - Pix/Transferência        |")
        print("| 3 - Extrato Bancário         |")
        print("| 4 - Excluir conta            |")
        print("| 5 - Alterar senha            |")
        print("| 0 - Sair da conta            |")
        print("================================")
        print(RESET)

        opcao = input(AZUL + "Opção: " + RESET).strip()

        if opcao == "1":
            consultar_cartao(usuario)
        elif opcao == "2":
            fazer_pix(usuario, usuarios)
        elif opcao == "3":
            mostrar_extrato(usuario)
        elif opcao == "4":
            if excluir_conta(usuario, usuarios):
                return
        elif opcao == "5":  # ★ NOVO
            alterar_senha(usuario)
        elif opcao == "0":
            print("\nSaindo da conta...")
            time.sleep(0.5)
            return
        else:
            print(VERMELHO + "\nOpção inválida." + RESET)
            time.sleep(0.8)



# desenha um cartão (débito ou crédito)
def exibir_cartao(cartao, em_uso):
    numero = cartao["numero"]
    numero_formatado = "{} {} {} {}".format(
        numero[0:4], numero[4:8], numero[8:12], numero[12:16]
    )
    titulo = "Cartão de " + cartao["tipo"]
    if em_uso:
        titulo += " [EM USO]"

    print(VERDE)
    print("================================")
    print("| {:<28} |".format(titulo))
    print("| {:<28} |".format("Bandeira: " + cartao["bandeira"]))
    print("|                              |")
    print("| {:<28} |".format(numero_formatado))
    print("| {:<28} |".format(cartao["titular"][:28]))
    print("| {:<28} |".format("Validade: " + cartao["validade"]))
    print("| {:<28} |".format("CVV: " + cartao["cvv"]))
    if cartao["tipo"] == "Crédito":
        disponivel = cartao["limite"] - cartao["limite_usado"]
        print("| {:<28} |".format("Limite: " + formatar_moeda(cartao["limite"])))
        print("| {:<28} |".format("Disponível: " + formatar_moeda(disponivel)))
    print("================================")
    print(RESET)


def escolher_cartao(usuario, acao):
    """Pergunta qual cartão (Débito/Crédito) o cliente quer usar na ação.
    Mostra só os cartões que ele possui. Retorna o tipo ou None."""
    tipos = [t for t in ("Débito", "Crédito") if t in usuario["cartoes"]]

    print("\nQual cartão deseja {}?".format(acao))
    for i, tipo in enumerate(tipos, start=1):
        print("{} - {}".format(i, tipo))
    print("0 - Cancelar")

    opcao = input(AZUL + "Opção: " + RESET).strip()
    if opcao.isdigit() and 1 <= int(opcao) <= len(tipos):
        return tipos[int(opcao) - 1]
    if opcao != "0":
        print(VERMELHO + "Opção inválida." + RESET)
        time.sleep(0.8)
    return None




#CONSULTAR CARTÃO
#Agora mostra os cartões e oferece 3 opções novas.
def consultar_cartao(usuario):
    while True:
        print(VERDE)
        print("================================")
        print("|        SEUS CARTÕES          |")
        print("================================")
        print(RESET)

        if not usuario["cartoes"]:
            print(VERMELHO + "Você não possui nenhum cartão." + RESET)
        for tipo in ("Débito", "Crédito"):
            if tipo in usuario["cartoes"]:
                exibir_cartao(
                    usuario["cartoes"][tipo], tipo == usuario["cartao_ativo"]
                )

        print(VERDE)
        print("================================")
        print("| 1 - Criar cartão de crédito  |")  
        print("| 2 - Alterar cartão           |")  
        print("| 3 - Excluir cartão           |")  
        print("| 0 - Voltar                   |")
        print("================================")
        print(RESET)

        opcao = input(AZUL + "Opção: " + RESET).strip()

        if opcao == "1":
            criar_cartao_credito(usuario)
        elif opcao == "2":
            alterar_cartao(usuario)
        elif opcao == "3":
            excluir_cartao(usuario)
        elif opcao == "0":
            return
        else:
            print(VERMELHO + "\nOpção inválida." + RESET)
            time.sleep(0.8)


#criar cartão de crédito (limite inicial de R$ 500,00)
def criar_cartao_credito(usuario):
    if "Crédito" in usuario["cartoes"]:
        print(VERMELHO + "\nVocê já possui um cartão de crédito." + RESET)
        input("Pressione ENTER para continuar...")
        return

    usuario["cartoes"]["Crédito"] = gerar_cartao(usuario["nome"], "Crédito")
    if usuario["cartao_ativo"] is None:
        usuario["cartao_ativo"] = "Crédito"

    print(VERDE + "\nCartão de crédito criado com sucesso!" + RESET)
    print("Limite inicial: {}".format(formatar_moeda(500.0)))
    input("Pressione ENTER para continuar...")


#escolher qual cartão será usado nas transferências
def alterar_cartao(usuario):
    if not usuario["cartoes"]:
        print(VERMELHO + "\nVocê não possui nenhum cartão." + RESET)
        input("Pressione ENTER para continuar...")
        return

    print("\nCartão em uso nas transferências: {}".format(usuario["cartao_ativo"]))
    tipo = escolher_cartao(usuario, "usar nas transferências")
    if tipo is None:
        return

    usuario["cartao_ativo"] = tipo
    print(VERDE + "\nAgora as transferências usarão o cartão de {}.".format(tipo) + RESET)
    input("Pressione ENTER para continuar...")


#excluir cartão (débito ou crédito)
def excluir_cartao(usuario):
    if not usuario["cartoes"]:
        print(VERMELHO + "\nVocê não possui nenhum cartão." + RESET)
        input("Pressione ENTER para continuar...")
        return

    tipo = escolher_cartao(usuario, "excluir")
    if tipo is None:
        return

    print(VERMELHO + "\nDeseja realmente excluir o cartão de {}?".format(tipo) + RESET)
    print("1 - Sim")
    print("2 - Não")
    if input(AZUL + "Opção: " + RESET).strip() != "1":
        print("\nExclusão cancelada.")
        time.sleep(0.8)
        return

    del usuario["cartoes"][tipo]
    print(VERDE + "\nCartão de {} excluído com sucesso.".format(tipo) + RESET)

    if usuario["cartao_ativo"] == tipo:
        restantes = list(usuario["cartoes"].keys())
        usuario["cartao_ativo"] = restantes[0] if restantes else None
        if usuario["cartao_ativo"]:
            print("As transferências agora usarão o cartão de {}.".format(
                usuario["cartao_ativo"]))
        else:
            print(VERMELHO + "Sem cartões, você não poderá fazer transferências." + RESET)
    input("Pressione ENTER para continuar...")



def fazer_pix(usuario, usuarios):
    #sem cartão, sem transferência
    if not usuario["cartoes"] or usuario["cartao_ativo"] is None:
        print(VERMELHO + "\nVocê não possui nenhum cartão." + RESET)
        print("Crie um cartão em 'Consultar Cartão' para fazer transferências.")
        input("Pressione ENTER para voltar...")
        return

    while True:
        forma = usuario["cartao_ativo"]  
        cartao = usuario["cartoes"][forma]

        print(VERDE)
        print("================================")
        print("|     PIX / TRANSFERÊNCIA      |")
        print("|                              |")
        print("| A chave Pix é o e-mail do    |")
        print("| destinatário.                |")
        print("| {:<28} |".format("Pagando com: " + forma))
        print("| 0 - Voltar                   |")
        print("================================")
        print(RESET)

        chave = input(AZUL + "Chave Pix: " + RESET).strip().lower()
        if chave == "0":
            return

        destino = next((u for u in usuarios if u["email"] == chave), None)

        if destino is None:
            print(VERMELHO + "\nChave Pix não encontrada." + RESET)
        elif destino is usuario:
            print(VERMELHO + "\nVocê não pode transferir para si mesmo." + RESET)
        else:
            valor = ler_valor(input(AZUL + "Valor da transação: " + RESET))

            
            if forma == "Débito":
                disponivel = usuario["saldo"]
            else:
                disponivel = cartao["limite"] - cartao["limite_usado"]

            if valor is None or valor <= 0:
                print(VERMELHO + "\nValor inválido." + RESET)
            elif valor > disponivel:
                if forma == "Débito":
                    print(VERMELHO + "\nSaldo insuficiente." + RESET)
                else:
                    print(VERMELHO + "\nLimite insuficiente." + RESET)
                print("Disponível: {}".format(formatar_moeda(disponivel)))
            else:
                print("\nDestinatário: {}".format(destino["nome"]))
                print("Valor: {}".format(formatar_moeda(valor)))
                print("Cartão: {}".format(forma))  

                while True:
                    senha = input(AZUL + "\nConfirme com sua senha: " + RESET)
                    if senha == usuario["senha"]:
                        break
                    print(VERMELHO + "Senha incorreta." + RESET)
                    if input("Tentar novamente? (s/n): ").strip().lower() != "s":
                        print("\nTransferência cancelada.")
                        time.sleep(0.8)
                        return

                preparar_usuario(destino)
                agora = datetime.now().strftime("%d/%m/%Y %H:%M")

                if forma == "Débito":
                    usuario["saldo"] -= valor
                else:
                    cartao["limite_usado"] += valor
                destino["saldo"] += valor

                usuario["extrato"].append({
                    "data": agora, "tipo": "Enviado", "forma": forma,
                    "pessoa": destino["nome"], "valor": valor,
                })
                destino["extrato"].append({
                    "data": agora, "tipo": "Recebido", "forma": "",
                    "pessoa": usuario["nome"], "valor": valor,
                })

                print(VERDE + "\nTransferência realizada com sucesso!" + RESET)
                print("Novo saldo: {}".format(formatar_moeda(usuario["saldo"])))
                if forma == "Crédito":
                    print("Limite disponível: {}".format(
                        formatar_moeda(cartao["limite"] - cartao["limite_usado"])))
                input("Pressione ENTER para voltar...")
                return

        if input("Tentar novamente? (s/n): ").strip().lower() != "s":
            return



def mostrar_extrato(usuario):
    print(VERDE)
    print("================================")
    print("|      EXTRATO BANCÁRIO        |")
    print("================================")
    print(RESET)

    if not usuario["extrato"]:
        print("Nenhuma transferência realizada ainda.")
    else:
        for item in usuario["extrato"]:
            if item["tipo"] == "Enviado":
                cor, sinal, rotulo = VERMELHO, "-", "Para: "
            else:
                cor, sinal, rotulo = VERDE, "+", "De:   "
            print("{}  {}{}{}".format(item["data"], rotulo, item["pessoa"], RESET))

            detalhe = " (Crédito)" if item.get("forma") == "Crédito" else ""
            print("{}{} {}{}{}".format(
                cor, sinal, formatar_moeda(item["valor"]), detalhe, RESET
            ))
            print("--------------------------------")

    print("Saldo atual: {}".format(formatar_moeda(usuario["saldo"])))
    input("\nPressione ENTER para voltar...")


def excluir_conta(usuario, usuarios):
    """Retorna True se a conta foi excluída."""

    print(VERMELHO)
    print("================================")
    print("|        EXCLUIR CONTA         |")
    print("================================")
    print(RESET)
    print("Você realmente deseja excluir sua conta?")
    print("Esta ação não pode ser desfeita.\n")
    print("1 - Sim")
    print("2 - Não")

    opcao = input(AZUL + "Opção: " + RESET).strip()

    if opcao == "1":
        usuarios.remove(usuario)
        print(VERDE + "\nConta excluída com sucesso." + RESET)
        time.sleep(1)
        return True

    print("\nExclusão cancelada.")
    time.sleep(0.8)
    return False

def alterar_senha(usuario):
    print(VERDE)
    print("================================")
    print("|        ALTERAR SENHA         |")
    print("================================")
    print(RESET)

    #Confirmar a senha atual
    while True:
        atual = input(AZUL + "Senha atual: " + RESET)
        if atual == usuario["senha"]:
            break
        print(VERMELHO + "Senha atual incorreta." + RESET)
        if input("Tentar novamente? (s/n): ").strip().lower() != "s":
            print("\nAlteração cancelada.")
            time.sleep(0.8)
            return

    #Nova senha + confirmação
    while True:
        nova = input(AZUL + "\nNova senha (mín. 4 caracteres): " + RESET)
        confirmar = input(AZUL + "Confirme a nova senha: " + RESET)

        erro = None
        if len(nova) < 4:
            erro = "A senha deve ter pelo menos 4 caracteres."
        elif nova == usuario["senha"]:
            erro = "A nova senha deve ser diferente da atual."
        elif nova != confirmar:
            erro = "As senhas não conferem."

        if erro is None:
            break
        print(VERMELHO + erro + RESET)
        if input("Tentar novamente? (s/n): ").strip().lower() != "s":
            print("\nAlteração cancelada.")
            time.sleep(0.8)
            return

    usuario["senha"] = nova
    print(VERDE + "\nSenha alterada com sucesso!" + RESET)
    input("Pressione ENTER para voltar...")
