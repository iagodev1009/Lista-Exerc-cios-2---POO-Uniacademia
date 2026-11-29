from datetime import datetime
from model.Cliente import Cliente
from model.Equipamento import Equipamento
from model.Locacao import Locacao


class Locadora:

    def __init__(self):
        self.__clientes = []
        self.__equipamentos = []
        self.__locacoes = []

    def getClientes(self):
        return self.__clientes

    def getEquipamentos(self):
        return self.__equipamentos

    def getLocacoes(self):
        return self.__locacoes

    def buscarCliente(self, codigo):
        for cliente in self.__clientes:
            if cliente.getCodigo() == codigo:
                return cliente
        return None

    def buscarEquipamento(self, codigo):
        for equipamento in self.__equipamentos:
            if equipamento.getCodigo() == codigo:
                return equipamento
        return None

    def buscarLocacao(self, codigo):
        for locacao in self.__locacoes:
            if locacao.getCodigo() == codigo:
                return locacao
        return None

    def carregarArquivos(self, arqClientes, arqEquipamentos, arqLocacoes):
        try:
            self.__carregarClientes(arqClientes)
        except FileNotFoundError:
            print("Arquivo não encontrado: " + arqClientes)
        try:
            self.__carregarEquipamentos(arqEquipamentos)
        except FileNotFoundError:
            print("Arquivo não encontrado: " + arqEquipamentos)
        try:
            self.__carregarLocacoes(arqLocacoes)
        except FileNotFoundError:
            print("Arquivo não encontrado: " + arqLocacoes)

    def __carregarClientes(self, nomeArquivo):
        with open(nomeArquivo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                campos = linha.strip().split(";")
                if len(campos) == 2:
                    self.__clientes.append(Cliente(int(campos[0]), campos[1]))

    def __carregarEquipamentos(self, nomeArquivo):
        with open(nomeArquivo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                campos = linha.strip().split(";")
                if len(campos) == 2:
                    self.__equipamentos.append(Equipamento(int(campos[0]), campos[1]))

    def __carregarLocacoes(self, nomeArquivo):
        with open(nomeArquivo, "r", encoding="utf-8") as arquivo:
            linhas = arquivo.readlines()

        # guarda as locacoes por codigo para juntar as linhas repetidas
        porCodigo = {}

        for i in range(len(linhas)):
            numeroLinha = i + 1
            campos = linhas[i].strip().split(";")
            if len(campos) < 4:
                continue

            codigoLocacao = int(campos[0])
            cliente = self.buscarCliente(int(campos[1]))
            equipamento = self.buscarEquipamento(int(campos[2]))
            dataRetirada = datetime.strptime(campos[3], "%d/%m/%Y")

            if cliente is None or equipamento is None:
                print("Linha " + str(numeroLinha) + " ignorada: cliente ou equipamento inexistente")
                continue

            locacao = porCodigo.get(codigoLocacao)
            if locacao is None:
                locacao = Locacao(codigoLocacao, cliente, dataRetirada)
                porCodigo[codigoLocacao] = locacao
                self.__locacoes.append(locacao)

            if locacao.addEquipamento(equipamento) == False:
                print("Linha " + str(numeroLinha) + " ignorada: locação com mais de 3 equipamentos")

    def listarLocacoes(self, codigoCliente, dataAtual):
        cliente = self.buscarCliente(codigoCliente)
        if cliente is None:
            print("Cliente inexistente")
            return

        print("Locações de " + cliente.getNome())

        doCliente = []
        for locacao in self.__locacoes:
            if locacao.getCliente().getCodigo() == codigoCliente:
                doCliente.append(locacao)
        doCliente.sort(key=lambda loc: loc.getCodigo())

        totalMultas = 0.0
        for locacao in doCliente:
            nomes = []
            for equip in locacao.getEquipamentos():
                nomes.append(equip.getNome())
            retirada = locacao.getDataRetirada().strftime("%d/%m/%Y")
            devolucao = locacao.dataDevolucao().strftime("%d/%m/%Y")
            atraso = locacao.diasAtraso(dataAtual)
            multa = locacao.calcularMulta(dataAtual)
            totalMultas = totalMultas + multa

            if atraso > 0:
                situacao = "atraso de " + str(atraso) + " dias"
            else:
                situacao = "no prazo"

            print("Locação " + str(locacao.getCodigo()) + " | " + ", ".join(nomes)
                  + " | retirada " + retirada + " | devolução até " + devolucao
                  + " | " + situacao + " | multa R$ " + format(multa, ".2f"))

        print("Total de multas: R$ " + format(totalMultas, ".2f"))

    def renovarLocacao(self, codigo, dataAtual):
        locacao = self.buscarLocacao(codigo)
        if locacao is None:
            raise ValueError("Locação inexistente")
        if locacao.diasAtraso(dataAtual) > 0:
            raise ValueError("Locação atrasada, não pode renovar")
        if locacao.getRenovacoes() >= 1:
            raise ValueError("Limite de renovações atingido")
        return locacao.renovar(dataAtual)
