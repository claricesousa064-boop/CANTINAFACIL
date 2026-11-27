from aluno import Aluno
from funcionario import Funcionario
from sistema_cadastro import SistemadeCadastro


def exibir_menu():
    print("\n=========================================")
    print("        CANTINA FÁCIL - CADASTROS      ")
    print("=========================================")
    print("1 - Cadastrar Aluno")
    print("2 - Cadastrar Funcionário")
    print("3 - Listar todas as pessoas cadastradas")
    print("4 - Buscar pessoa por nome ou matrícula")
    print("0 - Sair")
    print("=========================================")


def main():
    sistema = SistemadeCadastro()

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
            sistema.cadastrarPessoa(aluno)

        elif opcao == "2":
            print("\n--- Novo Cadastro de Funcionário ---")
            nome = input("Nome: ")
            matricula = input("Matrícula: ")
            cargo = input("Cargo (ex: Atendente, Caixa): ")
            turno = input("Turno (Manhã/Tarde): ")

            funcionario = Funcionario(nome, matricula, cargo, turno)
            sistema.cadastrarPessoa(funcionario)

        elif opcao == "3":
            sistema.Listar()

        elif opcao == "4":
            termo = input("\nDigite o nome ou a matrícula para buscar: ")
            encontrados = sistema.buscarPorNomeOuMatricula(termo)

            print("\n--- RESULTADO DA BUSCA ---")
            if not encontrados:
                print("Nenhuma pessoa encontrada com esse nome ou matrícula.")
            else:
                for pessoa in encontrados:
                    print(pessoa.SeApresentar())

        elif opcao == "0":
            print("\nEncerrando o sistema Cantina Fácil. Até logo!")
            break

        else:
            print("\n Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
