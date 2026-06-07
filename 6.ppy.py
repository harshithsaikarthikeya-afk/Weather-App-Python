from tkinter import *

root = Tk()
root.title("Weather App")
root.geometry("400x300")

def show_weather():
    city = city_entry.get().lower()

    weather_data = {
        "hyderabad": "Temperature: 32°C\nWeather: Sunny",
        "vijayawada": "Temperature: 34°C\nWeather: Clear",
        "guntur": "Temperature: 33°C\nWeather: Cloudy",
        "chennai": "Temperature: 35°C\nWeather: Sunny",
        "bangalore": "Temperature: 28°C\nWeather: Rainy"
    }

    if city in weather_data:
        result_label.config(text=weather_data[city])
    else:
        result_label.config(text="City Not Found")

title = Label(root,
              text="WEATHER APP",
              font=("Arial", 16, "bold"))
title.pack(pady=10)

city_entry = Entry(root, width=25)
city_entry.pack(pady=10)

Button(root,
       text="Get Weather",
       command=show_weather).pack(pady=5)

result_label = Label(root,
                     text="Enter City Name",
                     font=("Arial", 12))
result_label.pack(pady=20)

root.mainloop()
