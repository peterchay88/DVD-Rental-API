from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class FilmByActorIDMovie(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        from_attributes=True,
    )

    film_id: int
    title: str
    description: str | None


class FilmByActorID(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        from_attributes=True,
    )

    actor_id: int
    actor_name: str
    movies: list[FilmByActorIDMovie] = Field(default_factory=list)
