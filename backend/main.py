import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn
from app.core.config import settings
from app.features import dictionary_router


def register_routes(app: FastAPI):
    app.include_router(dictionary_router)


def init_app() -> FastAPI:
    app = FastAPI(title=settings.app_name, debug=settings.debug)

    app.add_middleware(
        CORSMiddleware,
        allow_origin_regex=r"http://localhost:\d+",
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    register_routes(app)

    app.mount(
        f"/{settings.client}",
        StaticFiles(directory=f"{settings.client}"),
        name=f"{settings.client}",
    )
    app.mount("/", StaticFiles(directory=f"{settings.client}", html=True), name="spa")

    os.makedirs("data", exist_ok=True)

    return app


if __name__ == "__main__":
    app = init_app()
    uvicorn.run(app, host=settings.app_host, port=settings.app_port)
