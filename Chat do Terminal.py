import os

# Dados globais
usuarios = {}  # Dicionário de usuários (email: {dados})
mensagens = []  # Lista de mensagens (dicionários)
usuario_logado = None  # Email do usuário logado


def limpar_tela():
    """Limpa o terminal usando comandos apropriados para cada SO"""
    os.system('cls' if os.name == 'nt' else 'clear')


def cadastrar_usuario():
    """Cadastra um novo usuário no sistema"""
    limpar_tela()
    print("--- CADASTRO DE USUÁRIO ---")

    email = input("Email: ")
    if email in usuarios:
        input("Email já cadastrado! Pressione Enter para voltar.")
        return

    nome = input("Nome: ")
    senha = input("Senha: ")

    usuarios[email] = {
        'nome': nome,
        'senha': senha,
        'contato': []
    }
    input("Cadastro realizado! Pressione Enter para continuar.")


def fazer_login():
    """Realiza o login do usuário"""
    global usuario_logado
    limpar_tela()
    print("--- LOGIN ---")

    email = input("Email: ")
    senha = input("Senha: ")

    if email in usuarios and usuarios[email]['senha'] == senha:
        usuario_logado = email
        input("Login realizado! Pressione Enter para continuar.")
    else:
        input("Credenciais inválidas! Pressione Enter para voltar.")


def enviar_mensagem():
    """Envia uma mensagem para outro usuário"""
    limpar_tela()
    print("--- ENVIAR MENSAGEM ---")

    if usuario_logado is None:
        input("Faça login primeiro! Pressione Enter para voltar.")
        return

    destinatario = input("Email do destinatário: ")
    if destinatario not in usuarios:
        input("Usuário não encontrado! Pressione Enter para voltar.")
        return

    texto = input("Mensagem: ")

    mensagens.append({
        'remetente': usuario_logado,
        'destinatario': destinatario,
        'texto': texto
    })

    # Adiciona aos contatos se necessário
    if destinatario not in usuarios[usuario_logado]['contato']:
        usuarios[usuario_logado]['contato'].append(destinatario)

    input("Mensagem enviada! Pressione Enter para continuar.")


def ver_mensagens():
    """Exibe mensagens e conversas do usuário"""
    limpar_tela()
    print("--- SUAS MENSAGENS ---")

    if usuario_logado is None:
        input("Faça login primeiro! Pressione Enter para voltar.")
        return

    # Agrupar mensagens por contato
    conversas = {}
    for msg in mensagens:
        if msg['remetente'] == usuario_logado or msg['destinatario'] == usuario_logado:
            outro = msg['remetente'] if msg['remetente'] != usuario_logado else msg['destinatario']
            if outro not in conversas:
                conversas[outro] = []
            conversas[outro].append(msg)

    # Exibir contatos
    print("\nSeus contatos:")
    for i, contato in enumerate(usuarios[usuario_logado]['contato'], 1):
        print(f"{i}. {contato} ({usuarios[contato]['nome']})")

    # Selecionar conversa
    try:
        opcao = int(input("\nVer conversa com (número): "))
        contato_selecionado = list(usuarios[usuario_logado]['contato'])[opcao - 1]
    except:
        input("Opção inválida! Pressione Enter para voltar.")
        return

    # Exibir conversa
    limpar_tela()
    print(f"--- CONVERSA COM {contato_selecionado} ---")
    for msg in conversas.get(contato_selecionado, []):
        prefixo = "VOCÊ: " if msg['remetente'] == usuario_logado else f"{usuarios[msg['remetente']]['nome']}: "
        print(f"{prefixo}{msg['texto']}")

    input("\nPressione Enter para voltar.")


def menu_principal():
    """Exibe o menu principal do sistema"""
    while True:
        limpar_tela()
        print("=== CHAT TERMINAL ===")
        if usuario_logado:
            print(f"Usuário: {usuarios[usuario_logado]['nome']}")
        print("\n1. Cadastrar usuário")
        print("2. Fazer login")
        print("3. Enviar mensagem")
        print("4. Ver mensagens")
        print("5. Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == '1':
            cadastrar_usuario()
        elif opcao == '2':
            fazer_login()
        elif opcao == '3':
            enviar_mensagem()
        elif opcao == '4':
            ver_mensagens()
        elif opcao == '5':
            limpar_tela()
            print("Saindo do chat... Até logo!")
            break
        else:
            input("Opção inválida! Pressione Enter para tentar novamente.")


# Iniciar o sistema
if __name__ == "__main__":
    menu_principal()