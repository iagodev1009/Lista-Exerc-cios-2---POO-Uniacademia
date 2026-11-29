import abc


class Usuario(abc.ABC):

    def __init__(self, codigo, nome, login, senha):
        self.__codigo = codigo
        self.__nome = nome
        self.__login = login
        self.__senha = senha

    def getCodigo(self):
        return self.__codigo

    def setCodigo(self, codigo):
        self.__codigo = codigo

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def getLogin(self):
        return self.__login

    def setLogin(self, login):
        self.__login = login

    def setSenha(self, senha):
        self.__senha = senha

    def autenticar(self, login, senha):
        if login == self.__login and senha == self.__senha:
            return True
        return False

    @abc.abstractmethod
    def tipo(self):
        pass

    @abc.abstractmethod
    def menu(self):
        pass
