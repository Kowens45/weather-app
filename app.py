import requests

def get_weather(city):
    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url)

        if response.status_code == 200:
            print("\nWeather Result:")
            print(response.text)
        else:
            print("Error: Could not fetch weather data.")

    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    city = input("Enter a city: ")
    get_weather(city)
