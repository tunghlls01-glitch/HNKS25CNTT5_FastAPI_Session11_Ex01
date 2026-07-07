from sqlalchemy import Column, Integer, String
from database import Base

class ParkingModel(Base):
    __tablename__= "parkings"
    id = Column(
        Integer,
        primary_key=True
    )
    slot_code = Column(
        String(50),
        unique= True,
        nullable=True
    )
    zone_name = Column(
        String(255), 
        nullable=True
    )
    max_weight = Column(
        Integer,
        nullable=True
    )
    is_available = Column(
        Integer,
        default= 1
    )
