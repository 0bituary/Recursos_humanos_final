from typing import Optional, List
from datetime import date
from decimal import Decimal

from sqlmodel import SQLModel, Field, Relationship


class Departamento(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(index=True, unique=True)
    descripcion: str
    ubicacion: str
    estado: bool = Field(default=True)

    empleados: List["Empleado"] = Relationship(back_populates="departamento")


class Cargo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(index=True, unique=True)
    salario_base: Decimal
    jerarquia: str
    descripcion: str
    estado: bool = Field(default=True)

    empleados: List["Empleado"] = Relationship(back_populates="cargo")


class Empleado(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    documento: str = Field(index=True, unique=True)
    correo: str = Field(index=True, unique=True)
    telefono: int
    fecha_ingreso: date
    estado: str = Field(default="Activo")

    departamento_id: int = Field(foreign_key="departamento.id")
    cargo_id: int = Field(foreign_key="cargo.id")

    departamento: Optional[Departamento] = Relationship(back_populates="empleados")
    cargo: Optional[Cargo] = Relationship(back_populates="empleados")

    nominas: List["Nomina"] = Relationship(back_populates="empleado")
    contratos: List["Contrato"] = Relationship(back_populates="empleado")
    permisos: List["Permiso"] = Relationship(back_populates="empleado")
    evaluaciones: List["EvaluacionDesempeno"] = Relationship(back_populates="empleado")


class Nomina(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    periodo_pago: str
    salario_base: Decimal
    deducciones: Decimal = Field(default=0)
    bonificaciones: Decimal = Field(default=0)
    neto_pagar: Decimal

    empleado_id: int = Field(foreign_key="empleado.id")
    empleado: Optional[Empleado] = Relationship(back_populates="nominas")


class Contrato(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tipo_contrato: str
    fecha_inicio: date
    fecha_fin: Optional[date] = None
    salario: Decimal
    condiciones_generales: str
    estado: str = Field(default="Activo")

    empleado_id: int = Field(foreign_key="empleado.id")
    empleado: Optional[Empleado] = Relationship(back_populates="contratos")


class Permiso(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tipo_permiso: str
    motivo: str
    fecha_inicio: date
    fecha_fin: date
    estado: str = Field(default="Pendiente")

    empleado_id: int = Field(foreign_key="empleado.id")
    empleado: Optional[Empleado] = Relationship(back_populates="permisos")


class EvaluacionDesempeno(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    fecha_evaluacion: date
    periodo_evaluado: str
    observaciones: str
    calificacion_general: Decimal

    empleado_id: int = Field(foreign_key="empleado.id")
    empleado: Optional[Empleado] = Relationship(back_populates="evaluaciones")