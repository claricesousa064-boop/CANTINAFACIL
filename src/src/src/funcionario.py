from pessoa import Pessoa


class Funcionario(Pessoa):
    def __init__(self, nome: str, matricula: str, cargo: str, turno: str):
        super().__init__(nome, matricula)
        self.__cargo = cargo
        self.__turno = turno

    @property
    def cargo(self) -> str:
        return self.__cargo

    @property
    def turno(self) -> str:
        return self.__turno

    def SeApresentar(self) -> str:
        return (
            f"[FUNCIONÁRIO] Nome: {self.nome} | Matrícula: {self.matricula} | "
            f"Cargo: {self.__cargo} | Turno: {self.__turno}"
        )
