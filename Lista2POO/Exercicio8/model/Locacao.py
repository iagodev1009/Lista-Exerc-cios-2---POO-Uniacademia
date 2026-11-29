from datetime import timedelta


class Locacao:

    def __init__(self, codigo, cliente, dataRetirada):
        self.__codigo = codigo
        self.__cliente = cliente
        self.__dataRetirada = dataRetirada
        self.__equipamentos = []
        self.__renovacoes = 0
        self.__prazoDias = 5

    def getCodigo(self):
        return self.__codigo

    def getCliente(self):
        return self.__cliente

    def getDataRetirada(self):
        return self.__dataRetirada

    def getEquipamentos(self):
        return self.__equipamentos

    def getRenovacoes(self):
        return self.__renovacoes

    def addEquipamento(self, equipamento):
        if len(self.__equipamentos) == 3:
            return False
        self.__equipamentos.append(equipamento)
        return True

    def dataDevolucao(self):
        return self.__dataRetirada + timedelta(days=self.__prazoDias)

    def diasAtraso(self, dataAtual):
        diferenca = dataAtual - self.dataDevolucao()
        if diferenca.days > 0:
            return diferenca.days
        return 0

    def calcularMulta(self, dataAtual):
        return self.diasAtraso(dataAtual) * 2.0 * len(self.__equipamentos)

    def renovar(self, dataAtual):
        self.__prazoDias = self.__prazoDias + 5
        self.__renovacoes = self.__renovacoes + 1
        return self.dataDevolucao()
