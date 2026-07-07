from fastapi import FastAPI,HTTPException,status
from datetime import datetime
from pydantic import BaseModel,Field
from typing import Optional

app = FastAPI()

tickets_db = [
    {"id": 1, "movie_name": "Doctor Strange 3", "room_code": "IMAX-01", "quantity": 2, "status": "confirmed", "created_at": "2026-07-01T19:00:00Z"},
    {"id": 2, "movie_name": "Avatar 3", "room_code": "PREMIUM-02", "quantity": 1, "status": "confirmed", "created_at": "2026-07-01T20:15:00Z"}
]

@app.get ("/ticket")
def display_ticket():
    return {
        "status":"200",
        "message":"lấy vé thành công",
        "data":tickets_db,
        "error":None,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "path": "/tickets"
    }
class Ticket(BaseModel):
    movie_name:str = Field(...,min_length=1)
    room_code:str = Field(...,min_length=1)
    quantity:int = Field(...,ge=1,le=10)

@app.post("/ticket",status_code=status.HTTP_201_CREATED)
def add_ticket(newticket:Ticket):
    for t in tickets_db:
        if t["movie_name"].lower() == newticket.movie_name.lower() and t["room_code"].lower() == newticket.room_code.lower():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "statusCode": 400,
                    "message": "Lỗi: Vé xem phim tại phòng chiếu này đã được đặt!",
                    "data": None,
                    "error": "ERR-CINE-01: Ticket conflict for movie and room combination.",
                    "timestamp": datetime.utcnow().isoformat() + "Z",
                    "path": "/tickets"
                }
            )
    new_ticket = {
        "id": len(tickets_db) + 1,
        "movie_name": newticket.movie_name,
        "room_code": newticket.room_code,
        "quantity": newticket.quantity,
        "status": "confirmed",
        "created_at": datetime.utcnow().isoformat() + "Z"
    }
    tickets_db.append(new_ticket)
    return{
        "statusCode": 201,
        "message": "Đặt vé thành công!",
        "data": new_ticket,
        "error": None,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "path": "/tickets"
    }