import sqlite3

# -------------------------
# CONEXÃO COM O BANCO
# -------------------------

conn = sqlite3.connect("funcionarios.db")
cursor = conn.cursor()

# -------------------------
# CRIAÇÃO DA TABELA
# -------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS funcionarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL
)
""")

conn.commit()

# -------------------------
# CREATE
# -------------------------

def cadastrar():

    nome = input("Digite o nome do funcionário: ")

    cursor.execute(
        "INSERT INTO funcionarios (nome) VALUES (?)",
        (nome,)
    )

    conn.commit()

    print("Funcionário cadastrado com sucesso!\n")

# -------------------------
# READ
# -------------------------

def listar():

    cursor.execute(
        "SELECT * FROM funcionarios"
    )

    funcionarios = cursor.fetchall()

    print("\n--- LISTA DE FUNCIONÁRIOS ---")

    if len(funcionarios) == 0:
        print("Nenhum funcionário cadastrado.")

    for funcionario in funcionarios:
        print(f"ID: {funcionario[0]} | Nome: {funcionario[1]}")

    print()

# -------------------------
# UPDATE
# -------------------------

def alterar():

    listar()

    id_funcionario = input("Digite o ID do funcionário: ")

    novo_nome = input("Digite o novo nome: ")

    cursor.execute(
        "UPDATE funcionarios SET nome = ? WHERE id = ?",
        (novo_nome, id_funcionario)
    )

    conn.commit()

    print("Funcionário alterado com sucesso!\n")

# -------------------------
# DELETE
# -------------------------

def excluir():

    listar()

    id_funcionario = input("Digite o ID que deseja excluir: ")

    cursor.execute(
        "DELETE FROM funcionarios WHERE id = ?",
        (id_funcionario,)
    )

    conn.commit()

    print("Funcionário excluído com sucesso!\n")

# -------------------------
# MENU
# -------------------------

while True:

    print("====== CRUD FUNCIONÁRIOS ======")
    print("1 - Cadastrar")
    print("2 - Listar")
    print("3 - Alterar")
    print("4 - Excluir")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        listar()

    elif opcao == "3":
        alterar()

    elif opcao == "4":
        excluir()

    elif opcao == "5":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.\n")

conn.close()