class Ticket:
    def __init__(self, placa, entrada):
        self.__placa = placa
        self.__entrada = entrada

    def getPlaca(self):
        return self.__placa

    def setPlaca(self, placa):
        self.__placa = placa

    def getEntrada(self):
        return self.__entrada

    def setEntrada(self, entrada):
        self.__entrada = entrada

    def permanencia(self, saida):
        if saida < self.__entrada:
            raise ValueError("Saída anterior à entrada")
        diferenca = saida - self.__entrada
        return int(diferenca.total_seconds() / 60)

    def calcularValor(self, saida):
        minutos = self.permanencia(saida)
        if minutos <= 15:
            return 0.0
        valor = 8.0
        if minutos > 60:
            horasExtras = (minutos - 60) // 60
            if (minutos - 60) % 60 > 0:
                horasExtras = horasExtras + 1
            valor = valor + 4.0 * horasExtras
        if valor > 40.0:
            valor = 40.0
        return valor