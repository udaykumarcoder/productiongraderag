from fastapi import FastAPI
import uvicorn
import logging
from contextlib import asynccontextmanager
from src.config import get_settings

#setup logging 
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan for the API.
    """
    logger.info("Starting RAG API...")
    settings = get_settings()
    app.state.settings = settings