from fastapi import FastAPI
from routers import notes

app = FastAPI(
    title="Notes API",
    description="A REST API to manage notes",
    version="1.0.0"
)

app.include_router(notes.router)

@app.get("/")
async def root():
    return {
        "Message": "Welcome to the Notes API",
        "documentation": "/docs",
        "endpoints": {
            "POST /notes": "Create a note",
            "GET /notes": "Get all notes",
            "PUT /notes/{id}": "Update a note",
            "DELETE /notes/{id}": "Delete a note"
        }
    }

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
