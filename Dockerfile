# 1. Usar una imagen oficial de Python como base (liviana)
FROM python:3.11-slim

# 2. Establecer el directorio de trabajo dentro del contenedor
WORKDIR /app

# 3. Copiar el archivo de requerimientos primero para aprovechar la caché de Docker
COPY requirements.txt .

# 4. Instalar las dependencias de Python
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copiar todo el contenido de nuestro proyecto dentro del contenedor
# (Esto incluye main.py y la carpeta modelos_entrenados/)
COPY . .

# 6. Exponer el puerto estándar que utiliza Fly.io
EXPOSE 8080

# 7. Comando para arrancar Uvicorn apuntando al puerto 8080
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]