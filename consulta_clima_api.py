import json
import urllib.request
LATITUDE =-15.607912874447253
LONGITUDE =-56.100580078033786
YOUR_API_KEY = "tu llave api"
resposta = urllib.request.urlopen(f'https://api.openweathermap.org/data/2.5/weather?lat={LATITUDE}&lon={LONGITUDE}&appid={YOUR_API_KEY}&units=metric&lang=pt_br')
#print(resposta)
cuerpo_resposta = resposta.read()
print(cuerpo_resposta)
#Converter os bytes para uma string (decodificar)
clima_string = cuerpo_resposta.decode('utf-8')
print(clima_string)
#Converter a string jsom para um Dicionario 
clima_string_json = json.loads(clima_string)
print(json.dumps(clima_string_json,indent=4, ensure_ascii=False))
temperatura = clima_string_json['main']['temp']
sensacao_termica = clima_string_json['main']['feels_like']
humidade = clima_string_json['main']['humidity']
descriçao_clima = clima_string_json['weather'][0]['description']
nome_cidade = clima_string_json['name']

print(f'Cidade: {nome_cidade}')
print(f'Temperatura: {temperatura} °C')
print(f'Humidade: {humidade}%')
print(f'Descrição: {descriçao_clima}')