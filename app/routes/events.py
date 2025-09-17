from fastapi import APIRouter, Depends, status,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func

from database.session import get_db
from database.models import Event,User,Attendee
from database.schemas import EventCreate,AttendeeCreate,UserCreate,UserLogin


router = APIRouter(prefix="/events", tags=["Events"])

#---------------------------------USER CREATION FOR TESTING PURPOSES---------------------------------#
@router.post("/user")
async def create_event_for_user(data:UserCreate,db: AsyncSession = Depends(get_db)):
    new_user=User(
        name=data.name,
        email=data.email,
        password=data.password,
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user

#----------------------------------Login-------------------------------------------#
@router.post("/login")
async def login_user(data:UserLogin,db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == data.email, User.password == data.password))
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=400, detail="Invalid email or password")
    return {"message": "Login successful", "user": user}
#------------------------------------EVENT CREATION------------------------------------#
@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_event(event_data: EventCreate, db: AsyncSession = Depends(get_db)):
    new_event = Event(
        name=event_data.name,
        location=event_data.location,
        start_time=event_data.start_time,
        end_time=event_data.end_time,
        max_capacity=event_data.max_capacity,
    )
    db.add(new_event)
    await db.commit()
    await db.refresh(new_event)
    return new_event

#------------------------------------GET ALL EVENTS------------------------------------#

@router.get("/", status_code=status.HTTP_200_OK)
async def get_all_events(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Event))
    events = result.scalars().all()
    return events

#------------------------------------REGISTER THE EVENT BY EVENT ID------------------------------------#
@router.post("/{event_id}/register", status_code=status.HTTP_201_CREATED)
async def register_for_event(
    event_id: int,
    attendee_data: AttendeeCreate,
    db: AsyncSession = Depends(get_db)
):
    # Check if event exists
    event = await db.get(Event, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    # Count attendees for this event
    result = await db.execute(
        select(func.count(Attendee.id)).where(Attendee.event_id == event_id)
    )
    attendee_count = result.scalar()
    if attendee_count >= event.max_capacity:
        raise HTTPException(status_code=400, detail="Event is already full")

    # Prevent duplicate registration
    result = await db.execute(
        select(Attendee).where(
            Attendee.event_id == event_id,
            Attendee.email == attendee_data.email
        )
    )
    existing_attendee = result.scalars().first()
    if existing_attendee:
        raise HTTPException(status_code=400, detail="This email is already registered for the event")

    new_attendee = Attendee(
        event_id=event_id,
        name=attendee_data.name,
        email=attendee_data.email,
    )
    db.add(new_attendee)
    await db.commit()
    await db.refresh(new_attendee)

    return new_attendee

@router.get("/{event_id}/attendees", status_code=status.HTTP_200_OK)
async def get_event_attendees(event_id: int, db: AsyncSession = Depends(get_db)):
    
    event = await db.get(Event, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

   
    result = await db.execute(
        select(Attendee).where(Attendee.event_id == event_id)
    )
    attendees = result.scalars().all()

    return attendees

from sqlalchemy.orm import selectinload

@router.get("/attendees", status_code=status.HTTP_200_OK)
async def get_all_attendees(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Attendee).options(selectinload(Attendee.event))
    )
    attendees = result.scalars().all()

    response = []
    for att in attendees:
        response.append({
            "id": att.id,
            "name": att.name,
            "email": att.email,
            "registered_at": att.registered_at,
            "event": {
                "id": att.event.id,
                "name": att.event.name
            } if att.event else None
        })

    return response
