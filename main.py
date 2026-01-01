from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import search, dossiers, acteurs, monitoring

app = FastAPI(title="Lobapp API", version="0.1.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(search.router)
app.include_router(dossiers.router)
app.include_router(acteurs.router)
app.include_router(monitoring.router)

@app.on_event("startup")
def on_startup():
    from models import SQLModel
    from database import engine
    SQLModel.metadata.create_all(engine)

@app.get("/")
def read_root():
    return {"message": "Welcome to Lobapp API"}
