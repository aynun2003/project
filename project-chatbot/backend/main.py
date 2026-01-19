from fastapi import FastAPI
from database.db import Base, engine
from routes.chat_routes import router as chat_router
from routes.image_routes import router as image_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Chatbot Backend")

app.include_router(chat_router)
app.include_router(image_router)
