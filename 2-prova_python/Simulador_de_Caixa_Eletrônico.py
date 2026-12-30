from decimal import Decimal, InvalidOperation

def menu(saldo):
    while True:
        opcao = input("1 - Sacar  2 - Depositar  3 - Extrato  0 - Sair: ").strip()
        if opcao == "0":
            print(f"Saldo final: R${saldo:.2f}")
            return
        if opcao == "3":
            print(f"Saldo: R${saldo:.2f}")
            continue
        if opcao not in ("1", "2"):
            print("Opção inválida.")
            continue
        try:
            valor = Decimal(input("Valor: ").replace(",", "."))
            if not valor.is_finite() or valor <= 0 or valor != valor.quantize(Decimal("0.01")):
                raise InvalidOperation
        except InvalidOperation:
            print("Valor inválido.")
            continue
        if opcao == "1" and valor > saldo:
            print("Saldo insuficiente.")
            continue
        saldo += valor if opcao == "2" else -valor
        print(f"Novo saldo: R${saldo:.2f}")


if __name__ == "__main__":
    menu(Decimal("1000"))
