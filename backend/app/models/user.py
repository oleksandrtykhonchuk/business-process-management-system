from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    
    # ПРОВЕРКА ТУТ: email обязателен (nullable=False) и уникален (unique=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    
    # full_name обязателен
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)
    
    # hashed_password обязателен
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)