# 🚀 Trabajo Integrador Final - Programación II
[cite_start]Desarrollo de una API REST con integración de modelos de Machine Learning utilizando FastAPI y desplegado en Fly.io[cite: 1, 2].

---

## 👥 Integrantes
* [cite_start]**Adalisa [Apellido]** - DNI: XXXXXXXX - email@ejemplo.com [cite: 14]
* [cite_start]**[Nombre Compañero]** - DNI: XXXXXXXX - email@ejemplo.com [cite: 14]
* [cite_start]**[Nombre Compañero]** - DNI: XXXXXXXX - email@ejemplo.com [cite: 14]

---

## 🌐 URLs del Proyecto
* [cite_start]**URL Pública de la API:** [https://tp-final.fly.dev](https://tp-final.fly.dev) [cite: 19]
* [cite_start]**Documentación Automática (Swagger):** [https://tp-final.fly.dev/docs](https://tp-final.fly.dev/docs) [cite: 20]

---

## 🛠️ Estructura y Endpoints de la API
[cite_start]La API cuenta con los siguientes endpoints únicos y obligatorios[cite: 42, 43]:

1. [cite_start]**`GET /status`**: Verifica el funcionamiento de la API[cite: 43].
2. [cite_start]**`GET /info`**: Devuelve la información general del proyecto, integrantes y modelos en formato JSON[cite: 43, 114].
3. [cite_start]**`POST /modelo1`**: Predicciones de clasificación utilizando el modelo entrenado con el dataset Iris[cite: 33, 43].
4. [cite_start]**`POST /modelo2`**: Predicciones de regresión utilizando el modelo entrenado con California Housing[cite: 38, 43].
5. [cite_start]**`GET /docs`**: Documentación automática e interactiva generada por FastAPI[cite: 43].

---

## 💻 Desarrollo Local (Testing)
[cite_start]Para correr la API localmente en tu computadora para hacer pruebas rápidas[cite: 46]:

1. Asegurarse de tener las dependencias instaladas:
   ```bash
   pip install -r requirements.txt# tp_final_programacion2
