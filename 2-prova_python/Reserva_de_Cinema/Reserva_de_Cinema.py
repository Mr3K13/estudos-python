from pathlib import Path
ARQUIVO = Path(__file__).with_name("Reservas.csv")
import csv
global tree

## Inicio

print("\n *********** Bem-vindos ***********")
print("\nObrigado por escolher o Cine Markin\n")
print("______________________________")

def escolher(titulo, opcoes, listar=False):
    while True:
        print(titulo)
        for numero, opcao in enumerate(opcoes, 1):
            print(numero, "-", opcao)
        resposta = input("Opção: ").strip()
        if listar and resposta == "666":
            if ARQUIVO.exists():
                with ARQUIVO.open(encoding="utf-8", newline="") as arquivo:
                    for linha in csv.reader(arquivo):
                        print(linha)
            return None
        if resposta not in [str(i) for i in range(1, len(opcoes)+1)]:
            print("Opção inválida.")
            continue
        escolha = opcoes[int(resposta)-1]
        if input(f"Confirmar {escolha}? 1 - SIM  2 - NÃO: ").strip() == "1":
            return escolha


def main():
    filme = escolher("Filmes em cartaz", ["Minecraft o Filme", "Os Vingadores 73", "Samara", "Capitão Angola"], True)
    if filme is None:
        return
    horario = escolher("Escolha o horário", ["13h", "15h", "17h"])
    nome = ""
    while not nome:
        nome = input("Digite o seu nome: ").strip()
    with ARQUIVO.open("a", encoding="utf-8", newline="") as arquivo:
        csv.writer(arquivo).writerow([nome, filme, horario])
    print("A sua reserva foi concluída.")


if __name__ == "__main__":
    main()
