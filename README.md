# Trabajo Integrador Final - Programación II
[cite_start]Desarrollo de una API REST con integración de modelos de Machine Learning utilizando FastAPI y desplegado en Fly.io[cite: 1, 2].

---

## Integrantes
* [cite_start]**Isabel Rivadero** - isa.work.rivadero@gmail.com
* [cite_start]**Eva Ortega** - maeva.oc@gmail.com
* [cite_start]**Agustin Lehrer** - Lerer918@gmail.com

---

## URLs del Proyecto
* [cite_start]**URL Pública de la API:** [https://tp-final.fly.dev](https://tp-final.fly.dev) [cite: 19]
* [cite_start]**Documentación Automática (Swagger):** [https://tp-final.fly.dev/docs](https://tp-final.fly.dev/docs) [cite: 20]

---

## Estructura y Endpoints de la API
[cite_start]La API cuenta con los siguientes endpoints únicos y obligatorios[cite: 42, 43]:

1. **`GET /status`**: Verifica el funcionamiento de la API.
2. **`GET /info`**: Devuelve la información general del proyecto, integrantes y modelos en formato JSON.
3. **`POST /modelo1`**: Predicciones de clasificación utilizando el modelo entrenado con el dataset Iris.
4. **`POST /modelo2`**: Predicciones de regresión utilizando el modelo entrenado con California Housing.
5. **`GET /docs`**: Documentación automática e interactiva generada por FastAPI.

---

## Desarrollo Local (Testing)
Para correr la API localmente:

1. Asegurarse de tener las dependencias instaladas dentro de tu entorno virtual:
   ```bash
   pip install -r requirements.txt
