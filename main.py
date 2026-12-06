#Primero importo de las diferentes carpetas
from app.routers import saludo
from fastapi import FastAPI

#Inicializamos fastapi
app = FastAPI()

#Enchufamos en app las rutas
app.include_router(saludo.router)
