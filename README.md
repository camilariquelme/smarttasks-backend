# SmartTasks API

API REST creada con Flask y SQLAlchemy para gestionar tareas (CRUD), consumida por un frontend en Angular.

## Requisitos

- Python 3.12
- pip
- Virtualenv (recomendado)

## Instalación

1. Clona este repositorio:
   ```bash
   git clone https://github.com/camilariquelme/smarttasks-backend.git
   cd smarttasks-backend
2. Crea y activa entorno virtual:

    python -m venv venv
    venv\Scripts\activate  # Windows


3. Instala dependencias:

   pip install -r requirements.txt


4. Ejecuta el servidor:

  python run.py


  El servidor se iniciará en http://127.0.0.1:5000.

## Funcionalidades

- Obtener lista de tareas

- Crear nuevas tareas

- Actualizar tareas

- Eliminar tareas

- Base de datos

La aplicación utiliza SQLite por defecto. El archivo database.db se genera automáticamente.



