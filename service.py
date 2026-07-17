```python
from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import Clinic, Doctor, License
from schemas import ClinicCreate, DoctorUpdate


def create_clinic(db: Session, clinic_data: ClinicCreate):
    try:
        clinic = Clinic(**clinic_data.model_dump())

        db.add(clinic)
        db.commit()
        db.refresh(clinic)

        return clinic

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Lỗi hệ thống"
        )


def get_clinic(db: Session, clinic_id: int):
    clinic = (
        db.query(Clinic)
        .filter(Clinic.id == clinic_id)
        .first()
    )

    if clinic is None:
        raise HTTPException(
            status_code=404,
            detail="Clinic không tồn tại"
        )

    return clinic


def update_doctor(
    db: Session,
    doctor_id: int,
    doctor_data: DoctorUpdate
):
    doctor = (
        db.query(Doctor)
        .filter(Doctor.id == doctor_id)
        .first()
    )

    if doctor is None:
        raise HTTPException(
            status_code=404,
            detail="Doctor không tồn tại"
        )

    try:
        update_data = doctor_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(doctor, key, value)

        db.commit()
        db.refresh(doctor)

        return doctor

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Lỗi hệ thống"
        )


def delete_license(db: Session, license_id: int):
    license = (
        db.query(License)
        .filter(License.id == license_id)
        .first()
    )

    if license is None:
        raise HTTPException(
            status_code=404,
            detail="License không tồn tại"
        )

    try:
        db.delete(license)
        db.commit()

        return {
            "message": "Xóa thành công"
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Lỗi hệ thống"
        )
```
