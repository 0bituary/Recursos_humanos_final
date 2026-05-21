from pydantic import BaseModel
from decimal import Decimal

class NominaCreate(BaseModel):
    empleado_id: int
    periodo_pago: str
    salario_base: Decimal
    deducciones: Decimal
    bonificaciones: Decimal
    neto_pagar: Decimal

class NominaRead(BaseModel):
    empleado_id: int
    periodo_pago: str
    salario_base: Decimal
    deducciones: Decimal
    bonificaciones: Decimal
    neto_pagar: Decimal

class NominaUpdatePartial(BaseModel):
    periodo_pago: str | None = None
    salario_base: Decimal | None = None
    deducciones: Decimal | None = None
    bonificaciones: Decimal | None = None
    neto_pagar: Decimal | None = None

class NominaDelete(BaseModel):
    is_active: bool