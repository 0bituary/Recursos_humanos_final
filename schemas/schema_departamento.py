from pydantic import BaseModel

class DepartamentoCreate(BaseModel):
    nombre: str
    descripcion: str
    ubicacion: str

class DepartamentoRead(BaseModel):
    nombre: str
    descripcion: str
    ubicacion: str
    estado: bool  


class DepartamentoUpdatePartial(BaseModel):
    nombre: str | None = None
    descripcion: str | None = None
    ubicacion: str | None = None
    estado: bool | None = None


class DepartamentoDelete(BaseModel):
    is_active: bool