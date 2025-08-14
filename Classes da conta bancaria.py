class ContaBancaria:
    def __init__(self, titular, numero_conta):

        self.titular = titular
        self.numero_conta = numero_conta
        self.saldo = 0

    def depositar(self, valor):

        if valor > 0:
            self.saldo += valor
        else:
            print("Valor de depósito deve ser positivo.")

    def sacar(self, valor):

        if valor <= self.saldo:
            self.saldo -= valor
        else:
            print("Saldo insuficiente para saque.")

    def consultar_saldo(self):

        print(f"Saldo atual: R${self.saldo:.2f}")

    def exibir_extrato(self):

        print(f"Titular: {self.titular}")
        print(f"Número da Conta: {self.numero_conta}")
        print(f"Saldo: R${self.saldo:.2f}")
