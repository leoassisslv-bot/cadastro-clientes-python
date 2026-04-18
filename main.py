from database.db import criar_tabela
from controllers.cliente_controller import (
    cadastrar_cliente,
    listar_clientes,
    buscar_cliente_por_id,
    atualizar_cliente,
    excluir_cliente
)


def exibir_menu():
    print("\n=== SISTEMA DE CADASTRO DE CLIENTES ===")
    print("1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Buscar cliente por ID")
    print("4 - Atualizar cliente")
    print("5 - Excluir cliente")
    print("0 - Sair")


def main():
    criar_tabela()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome: ").strip()
            email = input("Email: ").strip()
            telefone = input("Telefone: ").strip()

            if not nome or not email or not telefone:
                print("Todos os campos são obrigatórios.")
            else:
                cadastrar_cliente(nome, email, telefone)

        elif opcao == "2":
            listar_clientes()

        elif opcao == "3":
            try:
                cliente_id = int(input("Digite o ID do cliente: "))
                buscar_cliente_por_id(cliente_id)
            except ValueError:
                print("ID inválido.")

        elif opcao == "4":
            try:
                cliente_id = int(input("ID do cliente: "))
                nome = input("Novo nome: ").strip()
                email = input("Novo email: ").strip()
                telefone = input("Novo telefone: ").strip()

                if not nome or not email or not telefone:
                    print("Todos os campos são obrigatórios.")
                else:
                    atualizar_cliente(cliente_id, nome, email, telefone)
            except ValueError:
                print("ID inválido.")

        elif opcao == "5":
            try:
                cliente_id = int(input("ID do cliente para excluir: "))
                excluir_cliente(cliente_id)
            except ValueError:
                print("ID inválido.")

        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()