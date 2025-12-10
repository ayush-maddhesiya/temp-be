from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.services.db_service import init_db
from app.routers import auth, chat, projects
from app.core.config import settings

# Initialize database
init_db()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/")
async def root():
    return {"status": "ok", "message": "Backend is running!"}

# Include the routers
app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(projects.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)