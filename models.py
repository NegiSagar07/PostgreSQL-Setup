# models.py
from .db import Base  # You must import the SAME Base
from sqlalchemy.orm import Mapped, mapped_column #sqlalchemy 2.0 style of defining models

class User(Base): # <--- Inheriting from Base
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True)