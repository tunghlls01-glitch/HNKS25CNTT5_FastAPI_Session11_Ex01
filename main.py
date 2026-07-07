from fastapi import FastAPI, status, HTTPException, Depends, Request
from datetime import datetime
from sqlalchemy.orm import Session
from database import *
from models import *
from schemas import *
from ParkingServive import * 

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/parking-slots", response_model=APIResponse, status_code=status.HTTP_201_CREATED)
def create_parking(request: Request, ship: ParkingCreata, db: Session = Depends(get_db)):
    check = add_parking(ship, db)
    if check == 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã lỗi trùng"
        )
    return {
        "statusCode": 201,
        "message": "Thêm vị trí đỗ xe thành công",
        "error": None,
        "data": check,
        "path": request.url.path,
        "timestamp": datetime.now().isoformat()
    }
@app.get("/parking-slots", response_model=list[ParkingResponse])
def get_all_parking(db: Session = Depends(get_db)):
    return get_all(db)

@app.get("/parking-slots/{slot_id}", response_model=APIResponse)
def get_id_parking(slot_id: int, request: Request, db: Session = Depends(get_db)):
    new_lst = get_id(slot_id, db)
    if new_lst is None:
        raise HTTPException(
            status_code=404,
            detail="Parking slot not found"
        )
    return {
        "statusCode": 200,
        "message": "Lấy thông tin vị trí đỗ xe thành công",
        "error": None,
        "data": new_lst,
        "path": request.url.path,
        "timestamp": datetime.now().isoformat()
    }