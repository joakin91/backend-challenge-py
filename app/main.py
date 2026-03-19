
from fastapi import FastAPI
from .routes.index import router as api_router
from .middlewares.error_handler import error_handler

app = FastAPI()

# Middleware
app.middleware("http")(error_handler)

# Routes
app.include_router(api_router)
