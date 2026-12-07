#Importar tanto APIrouter como construir saludo
from fastapi import APIRouter, Depends
from app.services.saludo_service import construir_saludo
from app.security.api_key import comprobar_api_key

#Creamos el router y además ahora le añadimos una comprobación de la API KEY
router = APIRouter(dependencies=[Depends(comprobar_api_key)])

#Con el decorador dejamos claro que esto es un router
@router.get("/saludo")
def saludo(nombre="Gonzalo"):
    return {"mensaje": construir_saludo(nombre)}