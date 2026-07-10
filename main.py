import json


class Usuario:
    def __init__(self, id, nome, email, senha, ativo=True):
        self.id = id
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo

    def desativar(self):
        self.ativo = False

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "senha": self.senha,
            "ativo": self.ativo
        }


usuarios = []


def salvar_usuarios():
    dados = []

    for usuario in usuarios:
        dados.append(usuario.to_dict())

    with open("usuarios.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)


def carregar_usuarios():
    try:
        with open("usuarios.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

            for item in dados:
                usuario = Usuario(
                    item["id"],
                    item["nome"],
                    item["email"],
                    item["senha"],
                    item["ativo"]
                )

                usuarios.append(usuario)

    except FileNotFoundError:
        pass


def cadastrar_usuario():
    id_usuario = input("ID: ")
    nome = input("Nome: ")
    email = input("E-mail: ")
    senha = input("Senha: ")

    usuario = Usuario(id_usuario, nome, email, senha)

    usuarios.append(usuario)

    salvar_usuarios()

    print("Usuário cadastrado com sucesso!")


def listar_usuarios():
    for usuario in usuarios:
        print(usuario.nome, "-", usuario.email)


def buscar_usuario():
    email = input("Digite o e-mail: ")

    for usuario in usuarios:
        if usuario.email == email:
            print(usuario.nome)
            return

    print("Usuário não encontrado.")


def autenticar_usuario():
    email = input("E-mail: ")
    senha = input("Senha: ")

    for usuario in usuarios:
        if usuario.email == email and usuario.senha == senha:
            print("Login realizado!")
            return

    print("E-mail ou senha inválidos.")


def desativar_usuario():
    email = input("Digite o e-mail: ")

    for usuario in usuarios:
        if usuario.email == email:
            usuario.desativar()

            salvar_usuarios()

            print("Usuário desativado.")
            return

    print("Usuário não encontrado.")


carregar_usuarios()

while True:
    print("\n1 - Cadastrar usuário")
    print("2 - Listar usuários")
    print("3 - Buscar usuário")
    print("4 - Autenticar usuário")
    print("5 - Desativar usuário")
    print("6 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar_usuario()

    elif opcao == "2":
        listar_usuarios()

    elif opcao == "3":
        buscar_usuario()

    elif opcao == "4":
        autenticar_usuario()

    elif opcao == "5":
        desativar_usuario()

    elif opcao == "6":
        print("Encerrando...")
        break

    else:
        print("Opção inválida.")
