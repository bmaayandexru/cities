
# api_key = "71334234b61344b7a3c143f2bbbba118"
from opencage.geocoder import OpenCageGeocode
from tkinter import *

def get_coordinates(city, key):
    try:
        geocoder = OpenCageGeocode(key)
        results = geocoder.geocode(city, language='ru')
        if results:
            lat = round(results[0]['geometry']['lat'],2)
            lon = round(results[0]['geometry']['lng'],2)
            country = results[0]['components']['country']
            if 'stage' in results[0]['components']:
                region = results[0]['components']['state']
                return  f"Широта {lat}, Долгота {lon},\n Страна: {country}, Регион: {region}"
            else:
                return f"Широта {lat}, Долгота {lon},\n Страна: {country}"

        else:
            return "Город не найден"
    except Exception as e:
        return f"Error :{e}"

def show_coordinates():
    city = entry.get()
    coordinates = get_coordinates(city, key)
    label.config(text=f"Координаты города {city}: {coordinates}")


key = '71334234b61344b7a3c143f2bbbba118'
city = 'Эквадор'

coordinates=get_coordinates(city, key)
print()

root = Tk()
root.title("Координаты городов")
root.geometry("400x100+400+400")

entry = Entry()
entry.pack()

button = Button(text="Поиск координат", command=show_coordinates)
button.pack()

label = Label(text="Введите город и нажмите на кнопку")
label.pack()

root.mainloop()
