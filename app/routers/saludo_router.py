#Importar tanto APIrouter como construir saludo
from fastapi import APIRouter
from app.services.saludo_service import construir_saludo

#Creamos el router
router = APIRouter()

#Con el decorador dejamos claro que esto es un router
@router.get("/saludo")
def saludo(nombre="Gonzalo"):
    return {"mensaje": construir_saludo(nombre)}