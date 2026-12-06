from fastapi import Depends

from app.repositories import (
    get_film_repository,
    FilmRepository
)

class FilmService:

    def __init__(
            self,
            film_repository: FilmRepository
    ):
        self.film_repository = film_repository

    async def get_films_by_actor_id(self, actor_id: int):
        return await self.film_repository.get_films_by_actor_id(actor_id)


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