#Importar la librería
from fastapi import FastAPI

#Crear la aplicación, el objeto APP que irá cogiendo las rutas
app = FastAPI()

#Uso el decorador para que sepa que cuando le llega el GET tiene que ir ahí
@app.get("/saludo")


#Creo la función que recibe como parámetro el nombre
def saludo(nombre):
    #Devuelve el saludo: Hola {nombre}
    return {"mensaje": f"Hola, {nombre}"}
