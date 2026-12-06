from typing import (
    Protocol,
    Sequence
)

from app.models import FilmTable


class FilmRepositoryProtocol(Protocol):

    async def get_film_by_id(
            self,
            film_id: int
    ) -> FilmTable | None:
        ...

    async def get_films(
            self,
            limit: int
    ) -> Sequence[FilmTable] | None:
        ...

    async def get_films_by_actor_id(
            self,
            actor_id: int
    ) -> Sequence[FilmTable] | None:
        ...
