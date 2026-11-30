import csv
from dataclasses import dataclass
import os


@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str


ARQUIVO = "clientes.csv"


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def salvar_cliente():
    print("\n-- Cadastrar cliente --")
    nome = input("Nome: ").strip()
    email = input("E-mail: ").strip()
    telefone = input("Telefone: ").strip()

    if not nome or not email or not telefone:
        print("Todos os campos são obrigatórios!")
        return

    cliente = Cliente(nome, email, telefone)

    # Modo "a" (append): adiciona uma nova linha no final do arquivo
    with open(ARQUIVO, "a", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow([cliente.nome, cliente.email, cliente.telefone])

    print("Cliente cadastrado com sucesso!")


def mostrar_todos_clientes():
    print("\n-- Todos os clientes --")
    if not os.path.exists(ARQUIVO):
        print("Nenhum cliente cadastrado.")
        return

    # Modo "r" (read): abre o arquivo apenas para leitura
    with open(ARQUIVO, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.reader(arquivo)
        clientes_encontrados = False

        for i, linha in enumerate(leitor, start=1):
            clientes_encontrados = True
            print(f"{i}. {linha[0]} | {linha[1]} | {linha[2]}")

        if not clientes_encontrados:
            print("Nenhum cliente cadastrado.")


while True:
    limpar_tela()
    print("""
--- GESTÃO DE CLIENTES ---
1 - CADASTRAR CLIENTE
2 - EXIBIR TODOS OS CLIENTES
3 - SAIR
    """)

    try:
        opcao = int(input("Digite a opção desejada: "))
    except ValueError:
        print("\nDigite apenas números!")
        input("Pressione Enter para continuar...")
        continue

    match opcao:
        case 1:
            salvar_cliente()
            input("\nPressione Enter para continuar...")
        case 2:
            mostrar_todos_clientes()
            input("\nPressione Enter para continuar...")
        case 3:
            print("\nSaindo do sistema...")
            break
        case _:
            print("\nOpção inválida, tente novamente!")
            input("Pressione Enter para continuar...")