from countryinfo import CountryInfo
from pprint import pprint
import json

country_data = []

while True:
    country_name = input('Davlat nomini kriting: ')
    if country_name == 'stop':
        print("Dastur to'htadi!!!")
        with open("information.txt", mode="a", encoding="utf=8") as file:
            json.dump(country_data, file, indent=4, ensure_ascii=False)
            break

    try:
        get_country = CountryInfo(country_name)
        data = get_country.info()
        # pprint(data)

        name = data['name']
        area = data['area']
        capital = data['capital']
        til = data['languages']
        population = data['population']
        money = data['currencies']
        region = data['region']
        print(
        f'{name} haqida malumot: {name} {region} qitasida joylashgon bolib. Uni hududi: {area} km.kv ni tashkil etadi. {capital} poytaxti, Axoli soni {population} Valyuta , Til {til}')


        country_data.append({
           "name": name,
           "area": area,
           "capital": capital,
           "til": til,
           "population": population,
           "money": money,
           "region": region
       })

    except NameError:
        print("Xatolik !")




import requests

API_KEY = '6418b539e0697f54de8a3df65ebe9444'

parametrs = {
    'appid': API_KEY,
    'units': "metric",
    'lang': 'en',
}

while True:
    city_name = input("Shaxar nomini kiriting: ")

    try:
        parametrs['q'] = city_name
        requests = requests.get("https://api.openweathermap.org/data/2.5/weather", params=parametrs).json()

        name = requests['name']
        description = requests['weather'][0]['description']
        temp = requests['main']['temp']
        wind_speed = requests['wind']['speed']

        print(f"{name} shahrida  ob-havo  {description}\n"
              f"Havo harorati: {temp}C\n"
              f"shamolning tezligi: {wind_speed} m/sec\n")
    except:
        print("Kritilgan xatolikda muammo bor")