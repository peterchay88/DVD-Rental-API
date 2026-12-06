import logging

from fastapi import Depends

from app.repositories import (
    get_film_repository,
    FilmRepository
)
from app.schemas import (
    FilmByActorID,
    FilmByActorIDMovie
)

logger = logging.getLogger(__name__)


class FilmService:

    def __init__(
            self,
            film_repository: FilmRepository
    ):
        self.film_repository = film_repository

    async def get_films_by_actor_id(
            self,
            actor_id: int
    ) -> FilmByActorID | None:
        """
        Gets the films associated with a specific actor by their ID.
        Args:
            actor_id: Actor ID to query for associated films.

        Returns:
            A FilmByActorID instance associated with the given actor ID, or None if no films are found.
        """
        db_results = await self.film_repository.get_films_by_actor_id(actor_id)

        if not db_results:
            logger.warning("No films found for actor_id=%s", actor_id)
            return None

        # validate that all results have the same actor id and actor name
        for row in db_results:
            if row.actor.actor_id != actor_id:
                logger.error(
                    "Inconsistent actor_id in results: expected %s, got %s",
                    actor_id, row.actor.actor_id)
                raise ValueError(f"Inconsistent actor_id in results: expected {actor_id}, got {row.actor.actor_id}")

            if (f"{row.actor.first_name} {row.actor.last_name}" !=
                    f"{db_results[0].actor.first_name} {db_results[0].actor.last_name}"):
                logger.error(
                    "Inconsistent actor_name in results: expected %s, got %s",
                    f"{db_results[0].actor.first_name} {db_results[0].actor.last_name}",
                    f"{row.actor.first_name} {row.actor.last_name}"
                )
                raise ValueError(
                    f"Inconsistent actor_name in results: "
                    f"expected {db_results[0].actor.first_name} {db_results[0].actor.last_name}, "
                    f"got {row.actor.first_name} {row.actor.last_name}")

        actor_name = f"{db_results[0].actor.first_name} {db_results[0].actor.last_name}"
        movies = [FilmByActorIDMovie.model_validate(row) for row in db_results]

        film_by_actor_id = FilmByActorID(
            actor_id=actor_id,
            actor_name=actor_name,
            movies=movies
        )

        return film_by_actor_id


def get_film_service(
        film_repository: FilmRepository = Depends(get_film_repository)
) -> FilmService:
    """
    Factory function to get a FilmService instance using dependency injection.
    Args:
        film_repository: An instance of FilmRepository to be used by the FilmService.

    Returns:
        FilmService: An instance of FilmService with the provided FilmRepository.
    """
    return FilmService(film_repository)