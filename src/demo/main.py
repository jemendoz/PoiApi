import requests
from print_color import print
from pprint import pp as pprint

BASE_URL = "http://127.0.0.1:8000/api/v1/"
TEST_POI = {
    "nombre": "Fuente chachi",
    "tipo": "fuente",
    "coordenadas": {
        "latitud": 40.120434,
        "longitud": -2.573953
    }
}

def start():
    print("Demostración de la API", color="blue")
    while True:
        print("Que quieres hacer?", tag="?", tag_color="yellow")
        print("Buscar un punto por ID", tag="1", tag_color="magenta")
        print("Buscar una zona por ID", tag="2", tag_color="magenta")
        print("Buscar una zona por nombre", tag="3", tag_color="magenta")
        print("Buscar los puntos en una zona", tag="4", tag_color="magenta")
        print("Crear nuevo punto", tag="5", tag_color="magenta")
        print("Salir", tag="0", tag_color="magenta")
        print("Opcion: ", end="", tag=">", tag_color="yellow")
        opcion = input()
        if opcion == "1":
            print("Introduce el ID del punto: ", end="", tag=">", tag_color="yellow")
            try:
                poi_id = int(input())
            except:
                break
            res = requests.get(BASE_URL + f"search/poi_by_id?id={poi_id}")
            print("Resultado:", tag="+", tag_color="green")
            pprint(res.json())
        elif opcion == "2":
            print("Introduce el ID de la zona: ", end="", tag=">", tag_color="yellow")
            try:
                zone_id = int(input())
            except:
                break
            res = requests.get(BASE_URL + f"search/zone_by_id?id={zone_id}")
            print("Resultado:", tag="+", tag_color="green")
            pprint(res.json())
        elif opcion == "3":
            print("Introduce el query para la zona: ", end="", tag=">", tag_color="yellow")
            zone_query = input()
            res = requests.get(BASE_URL + f"search/zone_by_name?query={zone_query}")
            print("Resultado:", tag="+", tag_color="green")
            pprint(res.json())
        elif opcion == "4":
            print("Introduce el ID de la zona: ", end="", tag=">", tag_color="yellow")
            try:
                zone_id = int(input())
            except:
                break
            res = requests.get(BASE_URL + f"search/poi_by_zone?zone_id={zone_id}")
            print("Resultado:", tag="+", tag_color="green")
            pprint(res.json())
        elif opcion == "5":
            print("Introduce el tipo de la zona [fuente,buzon,contenedor]: ", end="", tag=">", tag_color="yellow")
            tipo = input()
            print("Introduce un nombre para el punto: ", end="", tag=">", tag_color="yellow")
            nombre = input()
            print("Introduce las coordenadas [(+/-)x.xxxxxx (+/-)x.xxxxxx]: ", end="", tag=">", tag_color="yellow")
            coordenadas = input().split(" ")

            poi_dato = {
                "tipo": tipo,
                "nombre": nombre,
                "coordenadas": {
                    "latitud": float(coordenadas[0]),
                    "longitud": float(coordenadas[1])
                }
            }
            
            res = requests.post(BASE_URL + f"create/poi", json=poi_dato)
            print("Resultado:", tag="+", tag_color="green")
            pprint(res.json())
        elif opcion == "0":
            exit()

