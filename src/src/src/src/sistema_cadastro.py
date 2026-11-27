from pessoa import Pessoa


class SistemadeCadastro:
    def __init__(self):
        self.__pessoas: list[Pessoa] = []

    def cadastrarPessoa(self, pessoa: Pessoa) -> None:
        self.__pessoas.append(pessoa)
        print(f"\n✅ {pessoa.nome} cadastrado(a) com sucesso!")

    def Listar(self) -> None:
        print("\n--- 📋 PESSOAS CADASTRADAS NA CANTINA FÁCIL ---")
        if not self.__pessoas:
            print("Nenhum registro encontrado.")
            return

        for i, pessoa in enumerate(self.__pessoas, start=1):
            print(f"{i}. {pessoa.SeApresentar()}")

    def buscarPorNomeOuMatricula(self, termo: str) -> list[Pessoa]:
        termo_limpo = termo.strip().lower()
        resultados = []

        for pessoa in self.__pessoas:
            if (
                termo_limpo in pessoa.nome.lower()
                or termo_limpo == pessoa.matricula.lower()
            ):
                resultados.append(pessoa)

        return resultados
