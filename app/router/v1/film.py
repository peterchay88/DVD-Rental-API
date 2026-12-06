import logging
from typing import Annotated

from fastapi import APIRouter, Depends, Response, status, Query

from app.schemas import (
    FilmByActorID,
    FilmRead
)
from app.repositories.film_repository import FilmRepository, get_film_repository
from app.schemas.json_data import JsonData
from app.schemas.json_error import (
    JsonError,
    T
)
from app.services import (
    FilmService,
    get_film_service
)

router = APIRouter()
logger = logging.getLogger(__name__)

film_repository_dependency = Annotated[FilmRepository, Depends(get_film_repository)]
film_service_dependency = Annotated[FilmService, Depends(get_film_service)]


@router.get("/film", tags=["films"])
async def get_film_by_id(
    film_repo: film_repository_dependency,
    response: Response = None,
    film_id: int = Query(..., description="The ID of the film to retrieve"),
) -> JsonError[str] | JsonData[FilmRead]:
    """
    Endpoint to retrieve a film by its ID.

    Args:
        film_id (int): The ID of the film to retrieve.
        film_repo (FilmRepository): The film repository, injected by FastAPI's dependency system.
        response (Response): Response object that stores the response from the API.
    """
    row = await film_repo.get_film_by_id(film_id)
    if not row:
        response.status_code = status.HTTP_404_NOT_FOUND
        return JsonError(error={"message": "Film not found"})
    
    film = FilmRead.model_validate(row)
    return JsonData(data=[film])


@router.get("/films", tags=["films"])
async def get_films(
    film_repo: film_repository_dependency,
    response: Response = None,
    limit: int = Query(0, description="The number of films to return.")
) -> JsonError[T] | JsonData[FilmRead]:
    """
    Endpoint to retrieve a list of films.
    Args:
        film_repo (FilmRepository): The film repository, injected by FastAPI's dependency system.
        response (Response): Response object that stores the response from the API.
        limit (int, optional): The number of rows to limit

    Returns:
        JsonError[str] | JsonData[FilmRead]: _description_
    """
    rows = await film_repo.get_films(limit)

    if not rows:
        response.status_code = status.HTTP_404_NOT_FOUND
        return JsonError(error={"message": "No films returned"})

    films = [FilmRead.model_validate(row) for row in rows]

    return JsonData(data=films)


@router.get("/films-by-actor-id/{actor_id}", tags=["films"])
async def get_films_by_actor_id(
    actor_id: int,
    film_service: film_service_dependency,
    response: Response = None,
    # actor_id: Annotated[int, "Actor ID"] = Query(None, description="Get films by actor ID"),
) -> JsonError[str] | JsonData[FilmByActorID]:
    """
    Endpoint to retrieve films associated with a specific actor by their ID.
    Args:
        actor_id: The ID of the actor to retrieve films for.
        film_service: Instance of FilmService, injected by FastAPI's dependency system.
        response: Response object that stores the response from the API.

    Returns:
        JsonError[str] | JsonData[FilmByActorID]: The result of the operation, either an error message or the data.
    """
    try:
        film_by_actor_id = await film_service.get_films_by_actor_id(actor_id)
    except ValueError as e:
        logger.error("Error retrieving films for actor_id=%s: %s", actor_id, str(e))
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return JsonError(error={"message": str(e)})

    if not film_by_actor_id:
        response.status_code = status.HTTP_404_NOT_FOUND
        return JsonError(error={"message": f"No films found for actor_id={actor_id}"})

    return JsonData(data=[film_by_actor_id])

