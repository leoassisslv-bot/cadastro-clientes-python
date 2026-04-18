from database.db import conectar
from models.cliente import Cliente


def cadastrar_cliente(nome, email, telefone):
    cliente = Cliente(nome, email, telefone)

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO clientes (nome, email, telefone)
        VALUES (?, ?, ?)
    """, (cliente.nome, cliente.email, cliente.telefone))

    conexao.commit()
    conexao.close()

    print("Cliente cadastrado com sucesso!")


def listar_clientes():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT id, nome, email, telefone FROM clientes")
    clientes = cursor.fetchall()

    conexao.close()

    if not clientes:
        print("Nenhum cliente cadastrado.")
        return

    print("\n=== LISTA DE CLIENTES ===")
    for cliente in clientes:
        print(f"ID: {cliente[0]}")
        print(f"Nome: {cliente[1]}")
        print(f"Email: {cliente[2]}")
        print(f"Telefone: {cliente[3]}")
        print("-" * 30)


def buscar_cliente_por_id(cliente_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT id, nome, email, telefone FROM clientes WHERE id = ?",
        (cliente_id,)
    )
    cliente = cursor.fetchone()

    conexao.close()

    if cliente:
        print("\n=== CLIENTE ENCONTRADO ===")
        print(f"ID: {cliente[0]}")
        print(f"Nome: {cliente[1]}")
        print(f"Email: {cliente[2]}")
        print(f"Telefone: {cliente[3]}")
    else:
        print("Cliente não encontrado.")


def atualizar_cliente(cliente_id, nome, email, telefone):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE clientes
        SET nome = ?, email = ?, telefone = ?
        WHERE id = ?
    """, (nome, email, telefone, cliente_id))

    conexao.commit()

    if cursor.rowcount > 0:
        print("Cliente atualizado com sucesso!")
    else:
        print("Cliente não encontrado.")

    conexao.close()


def excluir_cliente(cliente_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))
    conexao.commit()

    if cursor.rowcount > 0:
        print("Cliente excluído com sucesso!")
    else:
        print("Cliente não encontrado.")

    conexao.close()