# Asinxron kontekst menejerini yaratish uchun kutubxonadan dekoratorni import qilamiz
from contextlib import asynccontextmanager

# Veb-ilova yaratish uchun asosiy FastAPI klassini import qilamiz
from fastapi import FastAPI
import logging
from app.api.routes import router
# Loyha sozlamalarini (Settings) yuklash uchun maxsus klassni import qilamiz
from app.core.config import Settings

logger = logging.getLogger("uvicorn")
logger.info("*** BURAK_RAG STARTS ***")


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = Settings()  # Sozlamalar klassidan yangi obyekt (nusxa) olamiz

    # Yuklangan sozlamalarni ilovaning global 'state' (holat) obyektiga saqlaymiz
    app.state.settings = settings

    # Ilova ishga tushadi va so'rovlarni qabul qilishni boshlaydi (shu joyda to'xtab turadi)
    yield

# FastAPI ilovasini kerakli sarlavha, versiya va lifespan boshqaruvi bilan yaratamiz
app = FastAPI(title='JAYDARI RAG', version='1.0.0', lifespan=lifespan)

app.include_router(router)
