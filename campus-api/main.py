from fastapi import FastAPI
from routers import events

# Create the FastAPI application
app = FastAPI()

# Include the Events router
app.include_router(events.router)


@app.get("/")
def home():
    return {"message": "Campus API is working!"}
