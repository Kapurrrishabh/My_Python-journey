import requests
import json

url=f"http://api.weatherapi.com/v1/forecast.json?key=5261101ca9bc41a985175620252601&q=indore&days=1&aqi=no&alerts=no"
response=requests.get(url)
response_dic=json.loads(response.text)
print(response_dic)