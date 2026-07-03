from contextlib import asynccontextmanager

from fastapi import FastAPI

from dal.database import init_db, test_connexion
from api.routes import aventuriers, guildes, monstres, quetes


@asynccontextmanager
async def lifespan(app: FastAPI):
	if test_connexion():
		init_db(delete=False)
		print("[OK] Db initialisee avec succes")
	yield


app = FastAPI(
	title="API Guilde des Aventuriers",
	description="Gestion des guildes, aventuriers, quetes et monstres.",
	version="1.0.0",
	lifespan=lifespan,
)

app.include_router(guildes.router)
app.include_router(aventuriers.router)
app.include_router(quetes.router)
app.include_router(monstres.router)


@app.get("/", tags=["Racine"])
def racine():
	return {"message": "Bienvenue sur l'API de la Guilde des Aventuriers"}


if __name__ == "__main__":
	import uvicorn

	uvicorn.run("api.app:app", host="0.0.0.0", port=5000, reload=True)
