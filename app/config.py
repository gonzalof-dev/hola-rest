import os #Acceder a las variables de entorno

from dotenv import load_dotenv #Importar el .env para cargar el valor

#Cargo en .env
load_dotenv()

#Cargo la API KEY y NO uso valor por defecto en caso de fallo para garantizar seguridad
#En caso de que no se configure API KEY la idea será tirar a todos los usuarios
API_KEY = os.environ.get("API_KEY")