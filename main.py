from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine
import models
from routes.filieres import router as filieres
from routes.metiers import router as metiers
from routes.stats import router as stats


models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CodeStart API",
    description="API de la plateforme d'orientation CodeStart",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(filieres)
app.include_router(metiers)
app.include_router(stats)


@app.get("/")
def accueil():
    return {"message": "CodeStart API v2.0", "status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)