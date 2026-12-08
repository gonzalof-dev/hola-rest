from fastapi import Header, HTTPException #importamos librerías
from  app.config import API_KEY #Importamos config para acceder a la API KEY
import secrets #importo secrets para evitar ataques por timing

def comprobar_api_key(x_api_key: str = Header(default=None)):
    #Comprobamos que el token que nos pasan es el mismo que el de config
    if x_api_key == None or API_KEY == None or not secrets.compare_digest(x_api_key.encode(), API_KEY.encode()):
        #Elevamos un 401 (sin autorización) ante un None en la API KEY o en la proporcionada por user actuamos igual
        raise HTTPException(status_code=401, detail="No autorizado") 
 