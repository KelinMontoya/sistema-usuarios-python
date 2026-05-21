from dotenv import load_dotenv
import os

# Cargar variables de entorno
load_dotenv()

# Variables
APP_NAME = os.getenv("APP_NAME")
APP_VERSION = os.getenv("APP_VERSION")
ADMIN_USER = os.getenv("ADMIN_USER")
