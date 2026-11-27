from abc import ABC, abstractmethod


class Pessoa(ABC):
    def __init__(self, nome: str, matricula: str):
        self.__nome = nome
        self.__matricula = matricula

    @property
    def nome(self) -> str:
        return self.__nome

    @nome.setter
    def nome(self, valor: str):
        if valor.strip():
            self.__nome = valor

    @property
    def matricula(self) -> str:
        return self.__matricula

    @matricula.setter
    def matricula(self, valor: str):
        if valor.strip():
            self.__matricula = valor

    @abstractmethod
    def SeApresentar(self) -> str:
        pass
