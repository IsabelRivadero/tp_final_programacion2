"""
Schemas Pydantic para validación de datos de entrada y salida de la API.
"""

from pydantic import BaseModel, Field


# ─── Modelo 1: Iris (Clasificación) ─────────────────────────────────

class IrisInput(BaseModel):
    """Datos de entrada para predicción de especie de flor Iris."""
    sepal_length: float = Field(
        ..., gt=0, description="Largo del sépalo en cm", examples=[5.1]
    )
    sepal_width: float = Field(
        ..., gt=0, description="Ancho del sépalo en cm", examples=[3.5]
    )
    petal_length: float = Field(
        ..., gt=0, description="Largo del pétalo en cm", examples=[1.4]
    )
    petal_width: float = Field(
        ..., gt=0, description="Ancho del pétalo en cm", examples=[0.2]
    )


class IrisOutput(BaseModel):
    """Resultado de la predicción de clasificación Iris."""
    prediccion_id: int = Field(
        ..., description="Clase predicha (0, 1 o 2)"
    )
    especie_predicha: str = Field(
        ..., description="Nombre de la especie predicha"
    )
    probabilidades: dict[str, float] = Field(
        ..., description="Probabilidades calculadas para cada clase"
    )


# ─── Modelo 2: California Housing (Regresión) ───────────────────────

class HousingInput(BaseModel):
    """Datos de entrada para predicción de valor de vivienda en California."""
    MedInc: float = Field(
        ..., gt=0, description="Ingreso mediano del bloque (en decenas de miles de USD)",
        examples=[8.3252]
    )
    HouseAge: float = Field(
        ..., ge=0, description="Antigüedad mediana de las viviendas del bloque (años)",
        examples=[41.0]
    )
    AveRooms: float = Field(
        ..., gt=0, description="Promedio de habitaciones por vivienda",
        examples=[6.98]
    )
    AveBedrms: float = Field(
        ..., gt=0, description="Promedio de dormitorios por vivienda",
        examples=[1.02]
    )
    Population: float = Field(
        ..., gt=0, description="Población total del bloque censal",
        examples=[322.0]
    )
    AveOccup: float = Field(
        ..., gt=0, description="Ocupación promedio de habitantes por vivienda",
        examples=[2.55]
    )
    Latitude: float = Field(
        ..., ge=32.0, le=42.0,
        description="Latitud geográfica permitida para la región de California",
        examples=[37.88]
    )
    Longitude: float = Field(
        ..., ge=-125.0, le=-114.0,
        description="Longitud geográfica permitida para la región de California",
        examples=[-122.23]
    )


class HousingOutput(BaseModel):
    """Resultado de la predicción de valor de vivienda."""
    valor_predicho_crudo: float = Field(
        ..., description="Valor estimado obtenido directamente del modelo (en cientos de miles de USD)"
    )
    valor_estimado_usd: float = Field(
        ..., description="Valor de la vivienda convertido a dólares estadounidenses netos"
    )
    valor_formateado: str = Field(
        ..., description="Valor estimado con formato de moneda USD legible"
    )