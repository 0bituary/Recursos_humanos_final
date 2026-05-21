from pydantic import BaseModel
from datetime import date


class EmpleadoCreate(BaseModel):
    departamento_id: int
    cargo_id: int
    documento: str
    nombre: str
    correo: str
    telefono: int
    fecha_ingreso: date


class EmpleadoRead(BaseModel):
    departamento_id: int | None = None
    cargo_id: int | None = None
    documento: str
    nombre: str
    correo: str
    telefono: int
    fecha_ingreso: date
    estado: str


class EmpleadoUpdatePartial(BaseModel):
    departamento_id: int | None = None
    cargo_id: int | None = None
    documento: str | None = None
    nombre: str | None = None
    correo: str | None = None
    telefono: int | None = None
    fecha_ingreso: date | None = None
    estado: str | None = None


class EmpleadoDelete(BaseModel):
    is_active: bool