import requests

url = "https://api.open-meteo.com/v1/forecast"
geo_url = "https://geocoding-api.open-meteo.com/v1/search"

while True:
    city = input("Your city: ")
    geo_params = {
        "name": city,
        "count": 1
    }

    geo_response = requests.get(geo_url, params=geo_params)
    geo_data = geo_response.json()


    if "results" not in geo_data:
        print("City not found!")

    else:
        latitude = geo_data["results"][0]["latitude"]
        longitude = geo_data["results"][0]["longitude"]

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m"
        }


        response = requests.get(url, params=params)
        data = response.json()

        temperature = data["current"]["temperature_2m"]
        sign = data["current_units"]["temperature_2m"]

        print(f"{city}: {temperature} {sign}")
        break