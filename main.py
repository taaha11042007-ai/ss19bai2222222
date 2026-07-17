```python
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
import schemas
import service

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post(
    "/clinics",
    response_model=schemas.ClinicDetailResponse,
    status_code=201
)
def create_clinic(
    clinic: schemas.ClinicCreate,
    db: Session = Depends(get_db)
):
    return service.create_clinic(db, clinic)


@app.get(
    "/clinics/{clinic_id}",
    response_model=schemas.ClinicDetailResponse
)
def get_clinic(
    clinic_id: int,
    db: Session = Depends(get_db)
):
    return service.get_clinic(db, clinic_id)


@app.patch("/doctors/{doctor_id}")
def update_doctor(
    doctor_id: int,
    doctor: schemas.DoctorUpdate,
    db: Session = Depends(get_db)
):
    return service.update_doctor(
        db,
        doctor_id,
        doctor
    )


@app.delete("/licenses/{license_id}")
def delete_license(
    license_id: int,
    db: Session = Depends(get_db)
):
    return service.delete_license(
        db,
        license_id
    )
```
