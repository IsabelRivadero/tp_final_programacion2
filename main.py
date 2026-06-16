"""
TP Final Programación II
API REST con integración de modelos de Machine Learning.

Endpoints:
    GET  /status  → Verifica el funcionamiento de la API
    GET  /info    → Información general del proyecto y equipo
    POST /modelo1 → Predicción de clasificación (Iris)
    POST /modelo2 → Predicción de regresión (California Housing)
    GET  /docs    → Documentación automática (Swagger UI)
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from contextlib import asynccontextmanager
import joblib
import pandas as pd
import numpy as np


# ─── Configuración ──────────────────────────────────────────────────

NOMBRES_ESPECIES_IRIS = {0: "setosa", 1: "versicolor", 2: "virginica"}

FEATURE_NAMES_IRIS = [
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)",
]

FEATURE_NAMES_HOUSING = [
    "MedInc", "HouseAge", "AveRooms", "AveBedrms",
    "Population", "AveOccup", "Latitude", "Longitude",
]


# ─── Modelos Pydantic de entrada ────────────────────────────────────

class IrisInput(BaseModel):
    """Datos de entrada para predicción de especie de flor Iris."""
    sepal_length: float = Field(..., gt=0, description="Largo del sépalo en cm", examples=[5.1])
    sepal_width: float = Field(..., gt=0, description="Ancho del sépalo en cm", examples=[3.5])
    petal_length: float = Field(..., gt=0, description="Largo del pétalo en cm", examples=[1.4])
    petal_width: float = Field(..., gt=0, description="Ancho del pétalo en cm", examples=[0.2])


class HousingInput(BaseModel):
    """Datos de entrada para predicción de valor de vivienda en California."""
    MedInc: float = Field(..., description="Ingreso mediano del bloque (en decenas de miles de USD)", examples=[8.3252])
    HouseAge: float = Field(..., description="Antigüedad mediana de las viviendas del bloque (años)", examples=[41.0])
    AveRooms: float = Field(..., description="Promedio de habitaciones por vivienda", examples=[6.98])
    AveBedrms: float = Field(..., description="Promedio de dormitorios por vivienda", examples=[1.02])
    Population: float = Field(..., description="Población del bloque censal", examples=[322.0])
    AveOccup: float = Field(..., description="Ocupación promedio por vivienda", examples=[2.55])
    Latitude: float = Field(..., ge=32.0, le=42.0, description="Latitud geográfica", examples=[37.88])
    Longitude: float = Field(..., le=-114.0, ge=-125.0, description="Longitud geográfica", examples=[-122.23])


# ─── Carga de modelos al iniciar ────────────────────────────────────

modelos = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Carga los modelos de ML al iniciar la aplicación."""
    modelos["iris"] = joblib.load("modelos_entrenados/modelo_iris.pkl")
    modelos["housing"] = joblib.load("modelos_entrenados/modelo_housing.pkl")
    print("Modelos cargados exitosamente")
    yield
    modelos.clear()


# ─── Instancia de la API ────────────────────────────────────────────

app = FastAPI(
    title="API de Predicción con Machine Learning",
    description=(
        "API REST desarrollada con FastAPI que permite realizar predicciones "
        "de clasificación y regresión utilizando modelos entrenados con Scikit-Learn."
    ),
    version="1.0.0",
    lifespan=lifespan,
)


# ─── GET /status ─────────────────────────────────────────────────────

@app.get("/status", tags=["Estado"])
async def get_status():
    """Verificar el correcto funcionamiento de la API."""
    return {"status": "ok"}


# ─── GET /info ───────────────────────────────────────────────────────

@app.get("/info", tags=["Información"])
async def get_info():
    """Información general del proyecto, los integrantes y los modelos utilizados."""
    return {
        "materia": "Programación II",
        "proyecto": "API de Predicción con Machine Learning",
        "descripcion": (
            "API REST desarrollada con FastAPI que permite realizar predicciones "
            "de clasificación y regresión utilizando modelos entrenados con Scikit-Learn."
        ),
        "integrantes": [
            {
                "nombre": "Eva Ortega",
                "dni": "12345671",
                "email": "maeva.oc@gmail.com",
            },
            {
                "nombre": "Agustin Lerer",
                "dni": "12345672",
                "email": "Lerer918@gmail.com",
            },
            {
                "nombre": "Isabel Rivadero",
                "dni": "12345673",
                "email": "isa.work.rivadero@gmail.com",
            }
            
        ],
        "modelo_clasificacion": {
            "nombre": "Iris Flower Classifier",
            "tipo": "Clasificación",
            "dataset": "Iris Dataset",
            "algoritmo": "RandomForestClassifier",
            "descripcion": "Predice la especie de una flor Iris (Setosa, Versicolor, Virginica) basándose en sus medidas.",
            "endpoint": "/modelo1",
        },
        "modelo_regresion": {
            "nombre": "California Housing Price Predictor",
            "tipo": "Regresión",
            "dataset": "California Housing",
            "algoritmo": "Pipeline (StandardScaler + Regresor)",
            "descripcion": "Estima el valor promedio de una vivienda en un bloque de California.",
            "endpoint": "/modelo2",
        },
        "uso_endpoints": {
            "/modelo1": {
                "metodo": "POST",
                "descripcion": "Realiza una predicción de clasificación de especie de flor Iris.",
                "ejemplo_body": {
                    "sepal_length": 5.1,
                    "sepal_width": 3.5,
                    "petal_length": 1.4,
                    "petal_width": 0.2,
                },
            },
            "/modelo2": {
                "metodo": "POST",
                "descripcion": "Realiza una predicción de valor de vivienda en California.",
                "ejemplo_body": {
                    "MedInc": 8.3252,
                    "HouseAge": 41.0,
                    "AveRooms": 6.98,
                    "AveBedrms": 1.02,
                    "Population": 322.0,
                    "AveOccup": 2.55,
                    "Latitude": 37.88,
                    "Longitude": -122.23,
                },
            },
        },
    }


# ─── POST /modelo1 (Clasificación – Iris) ───────────────────────────

@app.post("/modelo1", tags=["Predicciones"])
async def predict_clasificacion(data: IrisInput):
    """
    Recibe las medidas del sépalo y pétalo de una flor Iris y devuelve:
    - La clase predicha (0, 1 o 2)
    - El nombre de la especie
    - Las probabilidades para cada clase
    """
    try:
        # Creacion de DataFrame con los nombres de features originales del modelo
        # para evitar warnings de sklearn
        df_input = pd.DataFrame(
            [[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]],
            columns=FEATURE_NAMES_IRIS,
        )

        modelo = modelos["iris"]
        prediccion = int(modelo.predict(df_input)[0])
        probabilidades = modelo.predict_proba(df_input)[0]

        return {
            "prediccion_id": prediccion,
            "especie_predicha": NOMBRES_ESPECIES_IRIS[prediccion],
            "probabilidades": {
                NOMBRES_ESPECIES_IRIS[i]: round(float(p), 4)
                for i, p in enumerate(probabilidades)
            },
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en la predicción: {str(e)}")


# ─── POST /modelo2 (Regresión – California Housing) ─────────────────

@app.post("/modelo2", tags=["Predicciones"])
async def predict_regresion(data: HousingInput):
    """
    Recibe características geográficas y edilicias de un bloque censal
    de California y devuelve el valor estimado de la vivienda.
    """
    try:
        # Creacion de DataFrame con los nombres de features originales del modelo
        df_input = pd.DataFrame(
            [[data.MedInc, data.HouseAge, data.AveRooms, data.AveBedrms,
              data.Population, data.AveOccup, data.Latitude, data.Longitude]],
            columns=FEATURE_NAMES_HOUSING,
        )

        modelo = modelos["housing"]
        prediccion = float(modelo.predict(df_input)[0])

        # El dataset expresa valores en cientos de miles de USD (ej: 2.3 = $230,000)
        valor_dolares = round(prediccion * 100_000, 2)

        return {
            "valor_predicho_crudo": round(prediccion, 4),
            "valor_estimado_usd": valor_dolares,
            "valor_formateado": f"USD {valor_dolares:,.2f}",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en la predicción: {str(e)}")


# NOTA: El endpoint /docs se genera automáticamente por FastAPI (Swagger UI).