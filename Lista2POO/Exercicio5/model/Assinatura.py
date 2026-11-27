import abc


class Assinatura(abc.ABC):
    def __init__(self, assinante):
        self.__assinante = assinante

    def getAssinante(self):
        return self.__assinante

    def setAssinante(self, assinante):
        self.__assinante = assinante

    @abc.abstractmethod
    def calcularMensalidade(self):
        pass

    @abc.abstractmethod
    def nomePlano(self):
        pass

    def descricao(self):
        return (f"{self.__assinante}: {self.nomePlano()}, "
                f"R$ {self.calcularMensalidade():.2f}")