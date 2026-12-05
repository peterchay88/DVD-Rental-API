import logging

from fastapi import Depends
from sqlalchemy import select, Sequence
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.deps import get_db
from app.models import (
    ActorTable,
    FilmTable,
    FilmActorTable
)

logger = logging.getLogger(__name__)


class FilmRepository:
    
    def __init__(self, db: AsyncSession):
        self.db = db
        self.actor_table = ActorTable
        self.film_actor_table = FilmActorTable
        self.film_table = FilmTable
        
    async def get_film_by_id(
        self, 
        film_id: int
        ) -> FilmTable | None:
        """
        Retrieve a film by its ID.

        Args:
            film_id (int): The ID of the film to retrieve.

        Returns:
            Film | None: The Film instance if found, otherwise None.
        """
        query = select(self.film_table).where(self.film_table.film_id == film_id)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()
    
    async def get_films(
        self,
        limit: int
    ) -> FilmTable | None:
        """
        Gets a a list of films

        Args:
            limit (int): The number of films to return
        """
        if limit < 0:
                    raise ValueError("Limit must be a positive integer.")
                
        if limit == 0:
            query = select(self.film_table).order_by("film_id")
        else:
            query = (
                select(self.film_table)
                    .limit(limit)
                    .order_by("film_id"))
        
        result = await self.db.execute(query)
        return result.scalars().all()

    async def get_films_by_actor_id(
            self,
            actor_id: int
    ) -> Sequence[FilmTable] | None:
        """
        Gets all films by actor ID
        Args:
            actor_id: Actor ID to filter by

        Returns:

        """
        logger.info(f"Getting films by actor ID: {actor_id}")
        query = (
            select(
                self.actor_table.first_name,
                self.actor_table.last_name,
                self.film_table.film_id,
                self.film_table.title,
                self.film_table.description
            ).join(
                self.film_actor_table,
                self.film_table.film_id == self.film_actor_table.film_id
            )
            .join(
                self.actor_table,
                self.actor_table.actor_id == self.film_actor_table.actor_id
            )
            .where(self.actor_table.actor_id == actor_id))

        result = await self.db.execute(query)
        return result.all()
    

def get_film_repository(db: AsyncSession = Depends(get_db)) -> FilmRepository:
    """
    Factory function to create and return an instance of FilmRepository.

    Returns:
        FilmRepository: An instance of the FilmRepository class.
    """
    return FilmRepository(db)