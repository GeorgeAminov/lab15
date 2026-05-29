from tkinter import *
import requests

root = Tk()

def get_film():
    film = filmField.get()
    key = "key"
    url = "https://www.omdbapi.com"
    params = {"apikey": key, "t": film}
    result = requests.get(url, params=params)
    film_result = result.json()
    if film_result["Response"] == "True":
        info["text"] = f"Title: {film_result['Title']}\nYear: {film_result['Year']}\nRating: {film_result['imdbRating']}"
    else:
        info["text"] = "Sorry, film not found"

root['bg'] = "black"
root.title("Movie rating")
root.geometry("400x300")
root.resizable(width=False, height=False)

frame_toptop = Frame(root, bg="#ffb700", bd=5)
frame_toptop.place(relx=0.13, rely=0.1, relwidth=0.74, relheight=0.1)

toptop_lable = Label(frame_toptop, bg="#ffb700", text="Film title:", font=20)
toptop_lable.pack()

frame_top = Frame(root, bg="#FAFAFA", bd=5)
frame_top.place(relx=0.13, rely=0.2, relwidth=0.74, relheight=0.2)

frame_bottom = Frame(root, bg="#FAFAFA", bd=5)
frame_bottom.place(relx=0.13, rely=0.6, relwidth=0.74, relheight=0.25)

frame_bottombottom = Frame(root, bg="#ffb700", bd=5)
frame_bottombottom.place(relx=0.13, rely=0.5, relwidth=0.74, relheight=0.1)

bottombottom_lable = Label(frame_bottombottom, bg="#ffb700", text="Film info:", font=20)
bottombottom_lable.pack()

filmField = Entry(frame_top, bg="#FAFAFA", font=30)
filmField.pack()

btn = Button(frame_top, text="Search", command=get_film)
btn.pack()

info = Label(frame_bottom, bg="white", font=40)
info.pack()

root.mainloop()