from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base_table import Base


class FilmActorTable(Base):
    __tablename__ = "film_actor"

    actor_id: Mapped[int] = mapped_column(primary_key=True)
    film_id: Mapped[int] = mapped_column(nullable=False)