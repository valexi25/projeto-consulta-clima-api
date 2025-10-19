# Projeto: Consulta de Clima com OpenWeatherMap

Este script em Python demonstra como consumir uma API web de terceiros para buscar dados meteorológicos em tempo real.

## 🎯 Objetivo

O objetivo é praticar o processo completo de consumo de uma API:
-   Realizar uma requisição HTTP (GET) para um endpoint de API.
-   Lidar com a resposta, que está no formato JSON.
-   Decodificar e "parsear" a resposta JSON para extrair dados específicos.
-   Exibir os dados de forma legível para o usuário.

## ⚙️ Funcionalidades

-   Utiliza a biblioteca nativa `urllib.request` para fazer a chamada de rede.
-   Utiliza a biblioteca nativa `json` para carregar a string de resposta em um dicionário Python.
-   Extrai informações como nome da cidade, temperatura, umidade e descrição do clima.
-   Imprime um resumo formatado das condições climáticas.

## ⚙️ Pré-requisitos

Para executar este script, você precisa de uma chave de API (API Key) do site [OpenWeatherMap](https://openweathermap.org/).

## 🚀 Como Executar

1.  Obtenha sua chave de API gratuita no site do [OpenWeatherMap](https://openweathermap.org/).
2.  No arquivo `consultar_clima.py`, substitua os valores das variáveis:
    * `YOUR_API_KEY` pela sua chave.
    * `LATITUDE` e `LONGITUDE` pelas coordenadas da localização que você deseja consultar.
3.  Execute o script:
    ```bash
    python consultar_clima.py
    ```