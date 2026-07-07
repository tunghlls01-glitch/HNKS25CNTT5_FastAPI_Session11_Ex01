from pydantic import BaseModel,Field
from typing import Optional
class ParkingCreata(BaseModel):
    slot_code: str = Field(..., min_length=3)
    zone_name: str
    max_weight: int = Field(..., gt= 0)

class ParkingResponse(BaseModel):
    id: int
    slot_code: str 
    zone_name: str
    max_weight: int
    is_available: int

    class config():
        from_attributes = True
class APIResponse(BaseModel):
    statusCode: int
    message: str
    error: Optional[str]
    data: Optional[ParkingResponse]
    path: str
    timestamp: str