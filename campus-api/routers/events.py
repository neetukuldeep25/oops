from fastapi import APIRouter

# Create a separate router for Events APIs
router = APIRouter(
    prefix="/events",
    tags=["Events"]
)

# Store our four campus events
events = [
    {"name": "Welcome Day", "day": "Monday"},
    {"name": "SQL Workshop", "day": "Wednesday"},
    {"name": "API Demo", "day": "Friday"},
    {"name": "Quiz", "day": "Monday"}
]

# API 1: Get all events
@router.get("/")
def get_events():
    return events


# API 2: Get events for a particular day
@router.get("/{day}")
def get_events_by_day(day: str):
    result = []

    for event in events:
        if event["day"].lower() == day.lower():
            result.append(event)

    return result
