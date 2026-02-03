import requests

API_KEY = "30ea34a9f81c09c7e4fa0d7557152a2e"

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

cidade = input("Digite o nome da cidade: \n")

# 📦 Parâmetros da requisição
params = {
    "q": cidade,
    "appid": API_KEY,
    "units": "metric",   # Celsius
    "lang": "pt_br"      # Português
}

# 📡 Faz a requisição
response = requests.get(BASE_URL, params=params)

# 🔍 Verifica se a requisição foi bem-sucedida
if response.status_code == 200:
    dados = response.json()

    temperatura = dados["main"]["temp"]
    umidade = dados["main"]["humidity"]
    condicao = dados["weather"][0]["description"]

    print("\n📍 Previsão do Tempo")
    print(f"Cidade: {cidade}")
    print(f"🌡️ Temperatura: {temperatura} °C")
    print(f"🌦️ Condição: {condicao}")
    print(f"💧 Umidade: {umidade}%")
else:
    print("❌ Cidade não encontrada ou erro na API.")