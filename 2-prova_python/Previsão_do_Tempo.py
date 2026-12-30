import requests

## Inicio

print("\n *********** Bem-vindos ***********")
print("\nObrigado por escolher o Mapa do Tempo Markin\n")
print("______________________________")

## Comunicação usuario

cidade = input("\nQual cidade você deseja?\nCidade: ")

## Api

import os
api = os.getenv("OPENWEATHER_API_KEY")
if not api:
    raise SystemExit("Configure OPENWEATHER_API_KEY.")
try:
    resposta = requests.get("https://api.openweathermap.org/data/2.5/weather",
                            params={"q": cidade, "appid": api, "lang": "pt_br", "units": "metric"},
                            timeout=10)
    resposta.raise_for_status()
    dados = resposta.json()
    descricao = dados["weather"][0]["description"]
    temperatura_a, temperatura_m, temperatura_M = (
        float(dados["main"][k]) for k in ("temp", "temp_min", "temp_max")
    )
except (requests.RequestException, ValueError, KeyError, IndexError, TypeError):
    raise SystemExit("Não foi possível consultar o clima. Confira a cidade e tente novamente.") from None

## Resposta para o usuario

print("\n______________________________")
print(f"\nO clima está: {descricao}\n\nTemperatura Atual:  {temperatura_a:.0f}°C\nTemperatura Mínima: {temperatura_m:.0f}°C\nTemperatura Máxima: {temperatura_M:.0f}°C\n")
print("______________________________\n")
