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
        
    async def get_film_by_id(
        self, 
        film_id: int
    ) -> FilmTable | None:
        """
        Retrieve a film by its ID.

        Args:
            film_id (int): The ID of the film to retrieve.

        Returns:
            FilmTable | None: The FilmTable instance if found, otherwise None.
        """
        query = select(FilmTable).where(FilmTable.film_id == film_id)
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
            query = select(FilmTable).order_by("film_id")
        else:
            query = (
                select(FilmTable)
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
                ActorTable.actor_id,
                ActorTable.first_name,
                ActorTable.last_name,
                FilmTable.film_id,
                FilmTable.title,
                FilmTable.description
            ).join(
                FilmActorTable,
                FilmTable.film_id == FilmActorTable.film_id
            )
            .join(
                ActorTable,
                ActorTable.actor_id == FilmActorTable.actor_id
            )
            .where(ActorTable.actor_id == actor_id))

        result = await self.db.execute(query)
        return result.all()
    

def get_film_repository(db: AsyncSession = Depends(get_db)) -> FilmRepository:
    """
    Factory function to create and return an instance of FilmRepository.

    Returns:
        FilmRepository: An instance of the FilmRepository class.
    """
    return FilmRepository(db)