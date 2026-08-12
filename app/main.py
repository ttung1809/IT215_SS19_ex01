from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app.schemas import (
    WarehouseCreate,
    WarehouseDetailResponse,
    PackageUpdate,
    PackageResponse
)
from app.service import (
    create_warehouse,
    get_warehouse_detail,
    update_package,
    delete_waybill
)

import app.models


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Supply Chain Management API"
)


@app.post(
    "/warehouses",
    response_model=WarehouseDetailResponse,
    status_code=status.HTTP_201_CREATED
)
def create_warehouse_api(
    warehouse_data: WarehouseCreate,
    db: Session = Depends(get_db)
):
    return create_warehouse(db, warehouse_data)


@app.get(
    "/warehouses/{warehouse_id}",
    response_model=WarehouseDetailResponse,
    status_code=status.HTTP_200_OK
)
def get_warehouse_api(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    warehouse = get_warehouse_detail(db, warehouse_id)

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    return warehouse


@app.patch(
    "/packages/{package_id}",
    response_model=PackageResponse,
    status_code=status.HTTP_200_OK
)
def update_package_api(
    package_id: int,
    package_data: PackageUpdate,
    db: Session = Depends(get_db)
):
    package = update_package(
        db,
        package_id,
        package_data
    )

    if not package:
        raise HTTPException(
            status_code=404,
            detail="Package not found"
        )

    return package


@app.delete(
    "/waybills/{waybill_id}",
    status_code=status.HTTP_200_OK
)
def delete_waybill_api(
    waybill_id: int,
    db: Session = Depends(get_db)
):
    waybill = delete_waybill(db, waybill_id)

    if not waybill:
        raise HTTPException(
            status_code=404,
            detail="Waybill not found"
        )

    return {
        "message": "Waybill deleted successfully",
        "waybill_id": waybill_id
    }
