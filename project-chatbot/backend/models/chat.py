from sqlalchemy import Column, Integer, Text
from database.db import Base

class Chat(Base):
    __tablename__ = "chats"
    id = Column(Integer, primary_key=True, index=True)
    role = Column(Text)
    content = Column(Text)
