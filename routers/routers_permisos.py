from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import Annotated

from models.models import Permiso, Empleado
from database.connection import get_session
from schemas import schema_permiso as ps


sessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter()


@router.post("/permisos", response_model=ps.PermisoRead)
def create_permiso(session: sessionDep, permiso_data: ps.PermisoCreate):
    empleado = session.get(Empleado, permiso_data.empleado_id)

    if not empleado or empleado.estado != "Activo":
        raise HTTPException(status_code=404, detail="Empleado no encontrado")

    new_permiso = Permiso(
        empleado_id=permiso_data.empleado_id,
        tipo_permiso=permiso_data.tipo_permiso,
        motivo=permiso_data.motivo,
        fecha_inicio=permiso_data.fecha_inicio,
        fecha_fin=permiso_data.fecha_fin
    )

    session.add(new_permiso)
    session.commit()
    session.refresh(new_permiso)

    return new_permiso


@router.get("/permisos", response_model=list[ps.PermisoRead])
def read_permisos(session: sessionDep):
    permisos = session.exec(
        select(Permiso).where(Permiso.estado != "Inactivo")
    ).all()

    return permisos


@router.get("/permisos/{permiso_id}", response_model=ps.PermisoRead)
def read_permiso(session: sessionDep, permiso_id: int):
    permiso = session.get(Permiso, permiso_id)

    if not permiso or permiso.estado == "Inactivo":
        raise HTTPException(status_code=404, detail="Permiso no encontrado")

    return permiso


@router.patch("/permisos/{permiso_id}", response_model=ps.PermisoRead)
def update_permiso(session: sessionDep, permiso_id: int, permiso_data: ps.PermisoUpdatePartial):
    permiso = session.get(Permiso, permiso_id)

    if not permiso or permiso.estado == "Inactivo":
        raise HTTPException(status_code=404, detail="Permiso no encontrado")

    campos_editables = {
        "tipo_permiso": permiso_data.tipo_permiso,
        "motivo": permiso_data.motivo,
        "fecha_inicio": permiso_data.fecha_inicio,
        "fecha_fin": permiso_data.fecha_fin,
        "estado": permiso_data.estado
    }

    for nombre_campo, valor in campos_editables.items():
        if valor is not None:
            setattr(permiso, nombre_campo, valor)

    session.add(permiso)
    session.commit()
    session.refresh(permiso)

    return permiso


@router.delete("/permisos/{permiso_id}", response_model=ps.PermisoDelete)
def delete_permiso(session: sessionDep, permiso_id: int):
    permiso = session.get(Permiso, permiso_id)

    if not permiso or permiso.estado == "Inactivo":
        raise HTTPException(status_code=404, detail="Permiso no encontrado")

    permiso.estado = "Inactivo"

    session.add(permiso)
    session.commit()
    session.refresh(permiso)

    return {"is_active": False}