from pydantic import BaseModel
from datetime import date


class PermisoCreate(BaseModel):
    empleado_id: int
    tipo_permiso: str
    motivo: str
    fecha_inicio: date
    fecha_fin: date

class PermisoRead(BaseModel):
    empleado_id: int
    tipo_permiso: str
    motivo: str
    fecha_inicio: date
    fecha_fin: date
    estado: str

class PermisoUpdatePartial(BaseModel):
    tipo_permiso: str | None = None
    motivo: str | None = None
    fecha_inicio: date | None = None
    fecha_fin: date | None = None
    estado: str | None = None


class PermisoDelete(BaseModel):
    is_active: bool