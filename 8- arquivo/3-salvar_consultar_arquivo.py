import os
from dataclasses import dataclass
os.system("cls")

@dataclass
class Cliente:
    nome: str
    idade: int
    altura: float

ARQUIVO = "DADOS_CLIENTES.csv"
QUANTIDADE_CLIENTE = 2
listar_clientes = []

def salvar_clientes(listar_clientes):
    with open (ARQUIVO, "a") as arquivos_clientes:
        for cliente in listar_clientes:
            arquivos_clientes.write(f"{cliente.nome}, {cliente.idade}, {cliente.altura}\n")
    print("Cliente Salvo com sucesso! \n")


for cliente in listar_clientes:
    print(f"Nome: {cliente.nome}")
    print(f"Idade: {cliente.idade}")
    print(f"Altura: {cliente.altura}")
    print("--------------------------")


def  ler_dados_clientes():
    with open(ARQUIVO, "r") as arquivo_clientes:
        for linha in arquivo_clientes:
            nome, idade, altura = linha.strip().split(",")
            listar_clientes.append(Cliente(
            nome=nome, idade=int(idade), altura=float(altura)
    ))

novo_cliente = Cliente(
        nome = input("DIGITE SEU NOME: "),
        idade = int(input("DIGITE SUA IDADE: ")),
        altura = float(input("DIGITE SUA ALTURA: "))
)
listar_clientes.append(novo_cliente)
salvar_clientes(listar_clientes)