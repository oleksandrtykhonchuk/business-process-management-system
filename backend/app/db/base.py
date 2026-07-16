from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


# импорт моделей
import app.models.user  # noqa