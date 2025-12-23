import requests
import json

url="https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,tether,binancecoin,solana&vs_currencies=usd&include_24hr_change=true"

responce=requests.get(url=url).json()

for coins,details in responce.items():
    price= details['usd']
    change=details['usd_24h_change']
    print(f"{coins}:${price} :{change}")
