from models import ParkingModel
from schemas import ParkingCreata
from sqlalchemy.orm import Session

def add_parking(park: ParkingCreata, db: Session):
    check = db.query(ParkingModel).filter(park.slot_code == ParkingModel.slot_code).first()
    if check is not None:
        return 1
    new_parking = ParkingModel(
        slot_code = park.slot_code,
        zone_name = park.zone_name,
        max_weight = park.max_weight
    )
    db.add(new_parking)
    db.commit()
    db.refresh(new_parking)
    return new_parking
    
def get_all(db: Session):
    return db.query(ParkingModel).all()

def get_id(slot_id: int, db: Session):
    return db.query(ParkingModel).filter(ParkingModel.id == slot_id).first()