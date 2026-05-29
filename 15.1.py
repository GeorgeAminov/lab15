from  tkinter import *
import requests

root = Tk()

def get_weather():
    city = cityField.get()
    key = "b17b85aba82afa2a4ff3d415766fa9fb"
    url = "http://api.openweathermap.org/data/2.5/weather"
    params = {"APPID": key, "q": city, "units": "metric"}
    result = requests.get(url, params=params)
    weather = result.json()
    info["text"] = f"{str(weather['name'])}: {weather['main']['temp']}"

root['bg'] = "#F0FFFF"
root.title("Погода")
root.geometry("500x500")
root.resizable(width=False, height=False)

frame_top = Frame(root, bg="#E0FFFF", bd=5)
frame_top.place(relx=0.30, rely=0.25, relwidth=0.4, relheight=0.10)

frame_bottom = Frame(root, bg="#E0FFFF", bd=5)
frame_bottom.place(relx=0.15, rely=0.55, relwidth=0.7, relheight=0.2)

cityField = Entry(frame_top, bg="white", font=30)
cityField.pack()

btn = Button(frame_top, text="Посмотреть погоду", command=get_weather)
btn.pack()

info = Label(frame_bottom, text="Погода в городе", bg="#ffb700", font=40)
info.pack()

root.mainloop()