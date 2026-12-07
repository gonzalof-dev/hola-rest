from fastapi import Header, HTTPException #importamos librerías
from  app.config import API_KEY #Importamos config para acceder a la API KEY


def comprobar_api_key(x_api_key: str = Header(default=None)):
    #Comprobamos que el token que nos pasan es el mismo que el de config
    if x_api_key != API_KEY or API_KEY is None:
        #Elevamos un 401 (sin autorización) ante un None en la API KEY actuamos igual
        raise HTTPException(status_code=401, detail="No autorizado") 
 