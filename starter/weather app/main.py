from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
import json
import io

def get_weather(city):
    url = f"http://api.weatherapi.com/v1/forecast.json?key=5261101ca9bc41a985175620252601&q=indore&days=1&aqi=no&alerts=no"
    response = requests.get(url)
    response_dic = json.loads(response.text)

    city = response_dic['location']['name']
    country = response_dic['location']['country']
    temperature = response_dic["current"]["temp_c"]
    icon = response_dic['current']['condition']['icon']
    weather = response_dic["current"]["condition"]["text"]
    return (city, country, temperature, icon, weather)

def search():
    global weather_icon
    city = city_text.get()
    try:
        weather = get_weather(city)
        location_lbl.config(text=f'{weather[0]}, {weather[1]}')
        temp_lbl.config(text='{:.1f}°C'.format(weather[2]))
        weather_lbl.config(text=weather[4])

        icon_url = "https:" + weather[3]
        icon_response = requests.get(icon_url)
        img_data = icon_response.content
        img = Image.open(io.BytesIO(img_data))
        img = img.resize((64, 64), Image.Resampling.LANCZOS)
        weather_icon = ImageTk.PhotoImage(img)
        image_lbl.config(image=weather_icon)
        image_lbl.image = weather_icon
    except:
        messagebox.showerror("Error", "Could not retrieve weather info.\nPlease check city name or internet connection.")

app = Tk()
app.title("Weather App")
app.geometry('350x400')
app.configure(bg='#d0f0fd')
city_text = StringVar()
title_lbl = Label(app, text="Weather Dashboard", font=('Arial', 18, 'bold'), bg='#d0f0fd', fg='#003366')
title_lbl.pack(pady=(15, 10))

city_entry = Entry(app, textvariable=city_text, font=('Arial', 14), bg='white', fg='black', justify='center')
city_entry.pack(pady=(5, 5), ipadx=10, ipady=5)

search_btn = Button(app, text='Search Weather', width=18, command=search, bg='#3399ff', fg='white', font=('Arial', 12, 'bold'))
search_btn.pack(pady=(5, 20))


location_lbl = Label(app, text='', font=('Arial', 16, 'bold'), bg='#d0f0fd', fg='#003366')
location_lbl.pack()

image_lbl = Label(app, bg='#d0f0fd')
image_lbl.pack(pady=10)

temp_lbl = Label(app, text='', font=('Arial', 14), bg='#d0f0fd', fg='#444444')
temp_lbl.pack()

weather_lbl = Label(app, text="", font=('Arial', 13), bg='#d0f0fd', fg='#444444')
weather_lbl.pack(pady=(5, 10))

app.mainloop()
