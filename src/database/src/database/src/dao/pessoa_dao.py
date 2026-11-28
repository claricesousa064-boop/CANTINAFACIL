from aluno import Aluno
from dao.pessoa_dao import PessoaDAO
from funcionario import Funcionario


def exibir_menu():
    print("\n=========================================")
    print("     CANTINA FÁCIL - BANCO DE DADOS    ")
    print("=========================================")
    print("1 - Cadastrar Aluno")
    print("2 - Cadastrar Funcionário")
    print("3 - Listar todas as pessoas cadastradas")
    print("4 - Buscar pessoa por nome ou matrícula")
    print("5 - Atualizar nome de um cadastro")
    print("6 - Excluir cadastro por matrícula")
    print("0 - Sair")
    print("=========================================")


def main():
    dao = PessoaDAO()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n--- Novo Cadastro de Aluno ---")
            nome = input("Nome: ")
            matricula = input("Matrícula: ")
            turma = input("Turma (ex: 3º Ano A): ")
            try:
                saldo = float(input("Saldo inicial na cantina (R$): ").replace(",", "."))
            except ValueError:
                saldo = 0.0

            aluno = Aluno(nome, matricula, turma, saldo)
            if dao.inserir(aluno):
                print(f" Aluno(a) {nome} salvo(a) no banco de dados!")

        elif opcao == "2":
            print("\n--- Novo Cadastro de Funcionário ---")
            nome = input("Nome: ")
            matricula = input("Matrícula: ")
            cargo = input("Cargo (ex: Atendente, Caixa): ")
            turno = input("Turno (Manhã/Tarde): ")

            funcionario = Funcionario(nome, matricula, cargo, turno)
            if dao.inserir(funcionario):
                print(f" Funcionário(a) {nome} salvo(a) no banco de dados!")

        elif opcao == "3":
            print("\n--- REGISTROS NO BANCO DE DADOS ---")
            pessoas = dao.listar_todos()
            if not pessoas:
                print("Nenhum registro encontrado.")
            else:
                for i, pessoa in enumerate(pessoas, start=1):
                    print(f"{i}. {pessoa.SeApresentar()}")

        elif opcao == "4":
            termo = input("\nDigite o nome ou a matrícula para buscar: ")
            encontrados = dao.buscar_por_termo(termo)
            print("\n--- 🔍 RESULTADO DA BUSCA ---")
            if not encontrados:
                print("Nenhum registro encontrado.")
            else:
                for pessoa in encontrados:
                    print(pessoa.SeApresentar())

        elif opcao == "5":
            matricula = input("\nDigite a matrícula do cadastro que deseja alterar: ")
            novo_nome = input("Digite o novo nome: ")
            if dao.atualizar_nome(matricula, novo_nome):
                print("Nome atualizado com sucesso no banco!")
            else:
                print("Matrícula não encontrada.")

        elif opcao == "6":
            matricula = input("\nDigite a matrícula do cadastro que deseja excluir: ")
            if dao.deletar(matricula):
                print(" Cadastro removido do banco de dados!")
            else:
                print(" Matrícula não encontrada.")

        elif opcao == "0":
            print("\nEncerrando o sistema Cantina Fácil. Até logo!")
            break

        else:
            print("\n Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
