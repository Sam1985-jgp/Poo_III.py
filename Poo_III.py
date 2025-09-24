class ContaBancaria:

    def __init__(self, titular: str, saldo: float = 0.0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor: float) -> bool:
        if valor > 0:
            self.saldo += valor
            return True
        return False

    def sacar(self, valor: float) -> bool:
        if 0 < valor <= self.saldo:
            self.saldo -= valor
            return True
        return False

    def exibir_saldo(self) -> str:
        return f"Saldo atual: R${self.saldo:.2f}"

    def saldo_insuficiente(self, valor: float) -> bool:
        return valor > self.saldo

conta = ContaBancaria("Arthur", 1000)

if conta.depositar(500):
    print("Depósito realizado com sucesso!")
else:
    print("Falha no depósito.")

if conta.sacar(2000):
    print("Saque realizado com sucesso!")
else:
    print("Saldo insuficiente ou valor inválido.")

print(conta.exibir_saldo())
if conta.saldo_insuficiente(2000):
    print("Saldo insuficiente para o saque.")
