# app/api/v1/flights.py
from fastapi import APIRouter, Depends, Query, HTTPException, status
from typing import List, Optional
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.flight import FlightOut, FlightCreate, FlightUpdate
from app.services.flight_service import (
    list_flights, search_flights, get_flight, create_flight, update_flight, delete_flight, get_flight_by_number
)

router = APIRouter(prefix="/api/v1", tags=["flights"])

@router.get("/flights/lookup/{key}", response_model=FlightOut)
def api_lookup_flight(key: str, db: Session = Depends(get_db)):
    k = key.strip()
    # try flight number (case-insensitive) first
    f = get_flight_by_number(db, k.upper())
    if f:
        return f

    # fallback: if pure digits, try numeric ID
    if k.isdigit():
        f = get_flight(db, int(k))
        if f:
            return f

    raise HTTPException(status_code=404, detail=f"Flight '{key}' not found")


@router.get("/flights", response_model=List[FlightOut])
def api_list_flights(limit: int = Query(50, ge=1, le=1000), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    return list_flights(db, limit=limit, offset=offset)

@router.get("/flights/search", response_model=List[FlightOut])
def api_search_flights(
    origin: Optional[str] = Query(None, min_length=2),
    destination: Optional[str] = Query(None, min_length=2),
    date: Optional[str] = Query(None, regex=r"^\d{4}-\d{2}-\d{2}$"),
    min_price: Optional[float] = Query(None, ge=0.0),
    max_price: Optional[float] = Query(None, ge=0.0),
    sort_by: Optional[str] = Query(None, regex="^(price|duration)$"),
    order: str = Query("asc", regex="^(asc|desc)$"),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    results = search_flights(db, origin, destination, date, min_price, max_price, sort_by, order, limit, offset)
    return results

# --- CRUD ---

@router.get("/flights/{flight_id}", response_model=FlightOut)
def api_get_flight(flight_id: int, db: Session = Depends(get_db)):
    f = get_flight(db, flight_id)
    if not f:
        raise HTTPException(status_code=404, detail="Flight not found")
    return f

@router.post("/flights", response_model=FlightOut, status_code=status.HTTP_201_CREATED)
def api_create_flight(flight_in: FlightCreate, db: Session = Depends(get_db)):
    existing = get_flight_by_number(db, flight_in.flight_number)
    if existing:
        raise HTTPException(status_code=400, detail="Flight number already exists")
    f = create_flight(db, flight_in)
    return f

@router.put("/flights/{flight_id}", response_model=FlightOut)
def api_update_flight(flight_id: int, updates: FlightUpdate, db: Session = Depends(get_db)):
    f = get_flight(db, flight_id)
    if not f:
        raise HTTPException(status_code=404, detail="Flight not found")
    if updates.flight_number:
        other = get_flight_by_number(db, updates.flight_number)
        if other and other.id != flight_id:
            raise HTTPException(status_code=400, detail="Flight number already used by another flight")
    updated = update_flight(db, f, updates)
    return updated

@router.delete("/flights/{flight_id}", status_code=status.HTTP_204_NO_CONTENT)
def api_delete_flight(flight_id: int, db: Session = Depends(get_db)):
    f = get_flight(db, flight_id)
    if not f:
        raise HTTPException(status_code=404, detail="Flight not found")
    delete_flight(db, f)
    return None
