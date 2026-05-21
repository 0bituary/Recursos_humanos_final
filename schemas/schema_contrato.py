from pydantic import BaseModel
from datetime import date
from decimal import Decimal


class ContratoCreate(BaseModel):
    empleado_id: int
    tipo_contrato: str
    fecha_inicio: date
    fecha_fin: date | None = None
    salario: Decimal
    condiciones_generales: str


class ContratoEmpleadoRead(BaseModel):
    empleado_id: int
    tipo_contrato: str
    fecha_inicio: date
    fecha_fin: date | None = None
    salario: Decimal
    condiciones_generales: str
    estado: str


class ContratoUpdatePartial(BaseModel):
    empleado_id: int | None = None
    tipo_contrato: str | None = None
    fecha_inicio: date | None = None
    fecha_fin: date | None = None
    salario: Decimal | None = None
    condiciones_generales: str | None = None
    estado: str | None = None


class ContratoDelete(BaseModel):
    is_active: bool