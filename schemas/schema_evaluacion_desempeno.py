from pydantic import BaseModel
from datetime import date
from decimal import Decimal


class EvaluacionCreate(BaseModel):
    empleado_id: int
    fecha_evaluacion: date
    periodo_evaluado: str
    observaciones: str
    calificacion_general: Decimal


class EvaluacionRead(BaseModel):
    empleado_id: int
    fecha_evaluacion: date
    periodo_evaluado: str
    observaciones: str
    calificacion_general: Decimal


class EvaluacionUpdatePartial(BaseModel):
    fecha_evaluacion: date | None = None
    periodo_evaluado: str | None = None
    observaciones: str | None = None
    calificacion_general: Decimal | None = None


class EvaluacionDelete(BaseModel):
    is_active: bool