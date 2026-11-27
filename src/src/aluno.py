from pessoa import Pessoa


class Aluno(Pessoa):
    def __init__(self, nome: str, matricula: str, turma: str, saldo: float = 0.0):
        super().__init__(nome, matricula)
        self.__turma = turma
        self.__saldo = saldo

    @property
    def turma(self) -> str:
        return self.__turma

    @property
    def saldo(self) -> float:
        return self.__saldo

    def SeApresentar(self) -> str:
        return (
            f"[ALUNO] Nome: {self.nome} | Matrícula: {self.matricula} | "
            f"Turma: {self.__turma} | Saldo Cantina: R$ {self.__saldo:.2f}"
        )
