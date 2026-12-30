import csv
from pathlib import Path

ARQUIVO = Path(__file__).with_name("dados.csv")


def dados_add(contato):
    with ARQUIVO.open("a", newline="", encoding="utf-8") as arquivo:
        csv.writer(arquivo).writerow(contato)


def ver_dados():
    if not ARQUIVO.exists():
        return []
    with ARQUIVO.open(newline="", encoding="utf-8") as arquivo:
        return list(csv.reader(arquivo))


def remover_dados(contato):
    dados = ver_dados()
    dados.remove(contato)
    temporario = ARQUIVO.with_suffix(".tmp")
    with temporario.open("w", newline="", encoding="utf-8") as arquivo:
        csv.writer(arquivo).writerows(dados)
    temporario.replace(ARQUIVO)


def pesquisar_dados(termo):
    return [linha for linha in ver_dados() if termo in linha]
