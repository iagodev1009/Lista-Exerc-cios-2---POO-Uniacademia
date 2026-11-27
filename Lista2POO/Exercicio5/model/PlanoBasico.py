from model.Assinatura import Assinatura


class PlanoBasico(Assinatura):
    def calcularMensalidade(self):
        return 20.0

    def nomePlano(self):
        return "Plano Básico"