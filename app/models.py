from sqlalchemy import Column, Integer, String, DateTime, Boolean
from datetime import datetime
from .database import Base

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)          # Название вещи
    description = Column(String, default="")        # Описание
    category = Column(String, default="other")      # Категория: документы, электроника, одежда и т.д.
    location = Column(String, default="")           # Где найдено/потеряно
    status = Column(String, default="found")        # found / lost / returned
    contact = Column(String, default="")            # Контакт для связи
    created_at = Column(DateTime, default=datetime.utcnow)
    is_returned = Column(Boolean, default=False)    # Возвращено владельцу
