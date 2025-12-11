# 1 IMAGEN BASE: Usamos una version ligera de Python 
# Es como decir: "Empieza construyendo una casa con los cimientos de python 3.10"
FROM python:3.10-slim

# 2 DIRECTORIO DE TRABAJO: Creamos una carpeta dentro del contenedor
# A partir de ahora, todo lo que hagamos sera dentro de esta carpeta
WORKDIR /app

# 3 INSTALACION DE DEPENDENCIAS: Copiamos el archivo de dependencias
# Primero copiamos solo el archivo de requisitos para aprovechar la cache de Docker
COPY requirements.txt .
# Le decimos a pip que instale las librerias necesarias
RUN pip install --no-cache-dir -r requirements.txt
# La opcion --no-cache-dir evita que pip guarde archivos temporales,
# 4 COPIAR EL CODIGO: Copiamos todo el codigo de la aplicacion
COPY . .

# 5 COMANDO DE ARRANQUE 
# Le decimos a Docker cual es el comando para iniciar la aplicacion
# Host 0.0.0.0 es vital en Docker para que la aplicacion sea accesible desde fuera del contenedor
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
