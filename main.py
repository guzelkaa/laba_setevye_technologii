"""
Система учёта обучения персонала.
Структура модулей — по аналогии с практическим занятием №7 (planner):
main.py, database/, models/, routes/.
"""
from fastapi import FastAPI
from contextlib import asynccontextmanager

from database.connection import init_db
from routes.auth import router as auth_router
from routes.catalog import router as catalog_router
from routes.assignments import router as assignment_router
from routes.progress import router as progress_router
from routes.tests import router as tests_router
from routes.certificates import router as cert_router
from routes.requests import router as request_router
from routes.notifications import router as notif_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="Система учёта обучения персонала",
    description="ЛР2: структура приложения по контекстам (микросервисный каркас)",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(auth_router)
app.include_router(catalog_router)
app.include_router(assignment_router)
app.include_router(progress_router)
app.include_router(tests_router)
app.include_router(cert_router)
app.include_router(request_router)
app.include_router(notif_router)


@app.get("/")
def root():
    return {"service": "learning-system", "lab": 2, "status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
