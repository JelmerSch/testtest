import requests

# 🔑 Zet hier je eigen API key
API_KEY = "fb750f17ee3b4b0eb1183920252507"

# 🌐 Basis-URL’s
BASE_FORECAST_URL = "http://api.weatherapi.com/v1/forecast.json"
BASE_AIR_QUALITY_URL = "http://api.weatherapi.com/v1/current.json"

# 🧹 Input validatie helpers
def get_valid_location():
    while True:
        stad = input("Voer een stad in: ").strip()
        land = input("Voer een land in: ").strip()
        if stad and land:
            return f"{stad},{land}"
        print("❌ Ongeldige invoer. Probeer opnieuw.")

def get_valid_day_count():
    while True:
        try:
            dagen = int(input("Hoeveel dagen vooruit wil je het weer zien? (1 t/m 3): "))
            if 1 <= dagen <= 3:
                return dagen
            else:
                print("❌ Kies een getal tussen 1 en 3.")
        except ValueError:
            print("❌ Ongeldige invoer. Voer een getal in.")

# 🌤 Functie 1: Voorspelling ophalen
def haal_voorspelling_op(locatie, dagen):
    params = {
        "key": API_KEY,
        "q": locatie,
        "days": dagen,
        "lang": "nl"
    }
    response = requests.get(BASE_FORECAST_URL, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        print("⚠️ We konden geen weersvoorspelling ophalen.")
        return None

# 🌫 Functie 2: Luchtkwaliteit ophalen (ander endpoint)
def haal_luchtkwaliteit_op(locatie):
    params = {
        "key": API_KEY,
        "q": locatie,
        "aqi": "yes"
    }
    response = requests.get(BASE_AIR_QUALITY_URL, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        print("⚠️ Kon luchtkwaliteit niet ophalen.")
        return None

# 🖨 Output helpers
def toon_voorspelling(data):
    print(f"\n📍 Locatie: {data['location']['name']}, {data['location']['country']}")
    for dag in data['forecast']['forecastday']:
        datum = dag['date']
        conditie = dag['day']['condition']['text']
        max_temp = dag['day']['maxtemp_c']
        min_temp = dag['day']['mintemp_c']
        regen_kans = dag['day']['daily_chance_of_rain']
        print(f"\n📅 {datum}")
        print(f"  Weer: {conditie}")
        print(f"  🌡️ Temp: {min_temp}°C - {max_temp}°C")
        print(f"  🌧️ Kans op regen: {regen_kans}%")

def toon_luchtkwaliteit(data):
    aq = data["current"]["air_quality"]
    print(f"\n🌫️ Luchtkwaliteit in {data['location']['name']} ({data['location']['country']}):")
    print(f"  PM2.5: {aq['pm2_5']:.2f}")
    print(f"  PM10: {aq['pm10']:.2f}")
    print(f"  CO: {aq['co']:.2f} μg/m3")
    print(f"  NO2: {aq['no2']:.2f} μg/m3")

# 🎛️ Menu
def hoofdmenu():
    while True:
        print("\n===== 🌍 WEERAPPLICATIE MENU =====")
        print("1. Weersvoorspelling bekijken")
        print("2. Luchtkwaliteit bekijken")
        print("3. Weer + luchtkwaliteit combineren")
        print("0. Afsluiten")

        keuze = input("Kies een optie: ").strip()

        if keuze == "1":
            locatie = get_valid_location()
            dagen = get_valid_day_count()
            data = haal_voorspelling_op(locatie, dagen)
            if data:
                toon_voorspelling(data)

        elif keuze == "2":
            locatie = get_valid_location()
            data = haal_luchtkwaliteit_op(locatie)
            if data:
                toon_luchtkwaliteit(data)

        elif keuze == "3":
            locatie = get_valid_location()
            dagen = get_valid_day_count()
            weer_data = haal_voorspelling_op(locatie, dagen)
            lucht_data = haal_luchtkwaliteit_op(locatie)

            if weer_data and lucht_data:
                toon_voorspelling(weer_data)
                toon_luchtkwaliteit(lucht_data)

        elif keuze == "0":
            print("Tot ziens! 👋")
            break
        else:
            print("❌ Ongeldige keuze. Probeer opnieuw.")

# 🟢 Startpunt
if __name__ == "__main__":
    hoofdmenu()