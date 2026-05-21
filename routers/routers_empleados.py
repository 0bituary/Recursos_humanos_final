from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import Annotated

from models.models import Empleado, Departamento, Cargo
from database.connection import get_session
from schemas import schema_empleado as es


sessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter()


@router.post("/empleados", response_model=es.EmpleadoRead)
def create_empleado(session: sessionDep, empleado_data: es.EmpleadoCreate):
    empleado_documento = session.exec(
        select(Empleado).where(Empleado.documento == empleado_data.documento)
    ).first()

    if empleado_documento:
        raise HTTPException(status_code=400, detail="Ya existe un empleado con este documento")

    empleado_correo = session.exec(
        select(Empleado).where(Empleado.correo == empleado_data.correo)
    ).first()

    if empleado_correo:
        raise HTTPException(status_code=400, detail="Ya existe un empleado con este correo")

    departamento = session.get(Departamento, empleado_data.departamento_id)

    if not departamento or not departamento.estado:
        raise HTTPException(status_code=404, detail="Departamento no encontrado")

    cargo = session.get(Cargo, empleado_data.cargo_id)

    if not cargo or not cargo.estado:
        raise HTTPException(status_code=404, detail="Cargo no encontrado")

    new_empleado = Empleado(
        departamento_id=empleado_data.departamento_id,
        cargo_id=empleado_data.cargo_id,
        documento=empleado_data.documento,
        nombre=empleado_data.nombre,
        correo=empleado_data.correo,
        telefono=empleado_data.telefono,
        fecha_ingreso=empleado_data.fecha_ingreso
    )

    session.add(new_empleado)
    session.commit()
    session.refresh(new_empleado)

    return new_empleado


@router.get("/empleados", response_model=list[es.EmpleadoRead])
def read_empleados(session: sessionDep):
    empleados = session.exec(
        select(Empleado).where(Empleado.estado == "Activo")
    ).all()

    return empleados


@router.get("/empleados/{empleado_id}", response_model=es.EmpleadoRead)
def read_empleado(session: sessionDep, empleado_id: int):
    empleado = session.get(Empleado, empleado_id)

    if not empleado or empleado.estado != "Activo":
        raise HTTPException(status_code=404, detail="Empleado no encontrado")

    return empleado


@router.patch("/empleados/{empleado_id}", response_model=es.EmpleadoRead)
def update_empleado(
    session: sessionDep,
    empleado_id: int,
    empleado_data: es.EmpleadoUpdatePartial
):
    empleado = session.get(Empleado, empleado_id)

    if not empleado or empleado.estado != "Activo":
        raise HTTPException(status_code=404, detail="Empleado no encontrado")

    if empleado_data.documento is not None:
        empleado_documento = session.exec(
            select(Empleado).where(
                Empleado.documento == empleado_data.documento,
                Empleado.id != empleado_id
            )
        ).first()

        if empleado_documento:
            raise HTTPException(status_code=400, detail="Ya existe otro empleado con este documento")

    if empleado_data.correo is not None:
        empleado_correo = session.exec(
            select(Empleado).where(
                Empleado.correo == empleado_data.correo,
                Empleado.id != empleado_id
            )
        ).first()

        if empleado_correo:
            raise HTTPException(status_code=400, detail="Ya existe otro empleado con este correo")

    if empleado_data.departamento_id is not None:
        departamento = session.get(Departamento, empleado_data.departamento_id)

        if not departamento or not departamento.estado:
            raise HTTPException(status_code=404, detail="Departamento no encontrado")

    if empleado_data.cargo_id is not None:
        cargo = session.get(Cargo, empleado_data.cargo_id)

        if not cargo or not cargo.estado:
            raise HTTPException(status_code=404, detail="Cargo no encontrado")

    campos_editables = {
        "departamento_id": empleado_data.departamento_id,
        "cargo_id": empleado_data.cargo_id,
        "documento": empleado_data.documento,
        "nombre": empleado_data.nombre,
        "correo": empleado_data.correo,
        "telefono": empleado_data.telefono,
        "fecha_ingreso": empleado_data.fecha_ingreso,
        "estado": empleado_data.estado
    }

    for nombre_campo, valor in campos_editables.items():
        if valor is not None:
            setattr(empleado, nombre_campo, valor)

    session.add(empleado)
    session.commit()
    session.refresh(empleado)

    return empleado


@router.delete("/empleados/{empleado_id}", response_model=es.EmpleadoDelete)
def delete_empleado(session: sessionDep, empleado_id: int):
    empleado = session.get(Empleado, empleado_id)

    if not empleado or empleado.estado != "Activo":
        raise HTTPException(status_code=404, detail="Empleado no encontrado")

    empleado.estado = "Inactivo"

    session.add(empleado)
    session.commit()
    session.refresh(empleado)

    return {"is_active": False} 