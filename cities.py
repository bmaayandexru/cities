

#
# api_key = "71334234b61344b7a3c143f2bbbba118"

from opencage.geocoder import OpenCageGeocode

def get_coordinates(city, key):
    try:
        geocoder = OpenCageGeocode(key)
        results = geocoder.geocode(city, language='ru')
        if results:
            lat = round(results[0]['geometry']['lat'],2)
            lon = round(results[0]['geometry']['lng'],2)
            return  f"Широта {lat}, Долгота {lon}"
        else:
            return "Город не найден"
    except Exception as e:
        return f"Error :{e}"

key = '71334234b61344b7a3c143f2bbbba118'
city = 'Эквадор'

coordinates=get_coordinates(city, key)
print(f"Координаты города {city}: {coordinates}")
