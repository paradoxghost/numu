from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers.dissemination import router as dissemination_router
from app.routers.geography import router as geography_router
from app.routers.health import router as health_router
from app.routers.interests import router as interests_router
from app.routers.learners import router as learners_router
from app.routers.summary import router as summary_router
from app.services.data_service import DataService
from app.utils.logging import configure_logging

configure_logging()
app = FastAPI(title=settings.app_name)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(summary_router)
app.include_router(dissemination_router)
app.include_router(interests_router)
app.include_router(geography_router)
app.include_router(learners_router)


@app.on_event("startup")
async def startup() -> None:
    await DataService().load()
