# hola-rest

Servicio REST de aprendizaje hecho con FastAPI.

## Puesta en marcha en una máquina nueva

1. Clonar el repositorio: `git clone https://github.com/gonzalof-dev/hola-rest.git`
2. Crear el entorno virtual: `python3 -m venv .venv`
3. Activarlo: `source .venv/bin/activate`
4. Instalar los paquetes: `pip install -r requirements.txt`
5. Crear el `.env` a partir de la plantilla: `cp .env.example .env`, y poner en él la clave `API_KEY`
6. Arrancar el servidor: `uvicorn main:app --reload`

## Probar el servicio

`curl -i -H "X-API-Key: TU_CLAVE" "http://127.0.0.1:8000/saludo?nombre=Rafa"`