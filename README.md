# Sistema Modular de Gestión de Usuarios

## Descripción

Proyecto desarrollado en Python aplicando:

- Entornos virtuales
- Gestión de dependencias
- Variables de entorno
- Modularización
- Validaciones
- Manejo de excepciones

---

# Crear entorno virtual

## Con venv

```bash
python -m venv venv
```

## Activar entorno virtual

### Windows

```bash
venv\Scripts\activate
```

---

# Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# Ejecutar el proyecto

```bash
python main.py
```

---

# Estructura del proyecto

```txt
sistema_usuarios/
│
├── app/
│   ├── usuarios/
│   └── config/
│
├── .env
├── main.py
├── requirements.txt
└── README.md
```

---

# Explicación modular

## gestor.py

Gestiona:
- Registro
- Listado
- Búsqueda de usuarios

## validaciones.py

Realiza:
- Validación de nombres
- Validación de edad

## settings.py

Carga variables de entorno usando python-dotenv.

---

# Variables de entorno

El sistema usa:

```env
APP_NAME
APP_VERSION
ADMIN_USER
```

---

# Dependencias

Las dependencias están almacenadas en:

```txt
requirements.txt
```

# Capturas del Proyecto

## 1. Creación del entorno virtual

En esta imagen se muestra la creación del entorno virtual utilizando el comando `python -m venv venv`, el cual permite aislar las dependencias del proyecto en un entorno independiente.

![Creación del entorno virtual](screenshots/1.png)


## 2. Activación del entorno virtual

La siguiente captura evidencia la activación del entorno virtual desde Git Bash, verificando que el entorno se encuentra activo mediante el prefijo `(venv)` en la terminal.

![Activación del entorno](screenshots/2.png)

## 3. Instalación de python-dotenv

En esta captura se observa la instalación de la librería `python-dotenv`, utilizada para gestionar variables de entorno dentro del proyecto.

![Instalación de python-dotenv](screenshots/3.png)


## 4. Ejecución del sistema

La imagen muestra la ejecución correcta del sistema desarrollado en Python, incluyendo la visualización del menú principal y el funcionamiento de la aplicación.

![Ejecución del sistema](screenshots/4.png)


## 5. Registro de usuario

En esta evidencia se presenta el proceso de registro de un usuario dentro del sistema, mostrando el ingreso de datos y la confirmación del registro exitoso.

![Registro de usuario](screenshots/5.png)


## Listar usuarios

![Listar usuarios](screenshots/6.png)
 
 ## Buscar usuario

 ![Buscar usuario](screenshots/7.png)

 ## Salir

 ![salir](screenshots/8.png)
---

# Reflexión final

La modularización permite organizar mejor el código y facilitar el mantenimiento. Los entornos virtuales ayudan a aislar dependencias evitando conflictos entre proyectos. Las variables de entorno mejoran la seguridad y flexibilidad de las configuraciones.

---

# Autor

Kelin Montoya
Analisis y Desarrollo de Software
pip freeze > requirements.txt