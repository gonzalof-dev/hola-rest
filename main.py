#Importar la librería
from fastapi import FastAPI
from app.services.saludo import construir_saludo

#Crear la aplicación, el objeto APP que irá cogiendo las rutas
app = FastAPI()

#Uso el decorador para que sepa que cuando le llega el GET tiene que ir ahí
@app.get("/saludo")
def saludo(nombre="Gonzalo"):           #Creo la función que recibe como parámetro el nombre
    #Devuelve el saludo: Hola {nombre}, pero modulado, esto es, usando la función que hemos creado en servicio
    return {"mensaje": construir_saludo(nombre)}
