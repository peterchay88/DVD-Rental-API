from __future__ import annotations

import logging
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response, status

from app.repositories import ActorsRepository, get_actors_repository
from app.schemas.actor_read import ActorRead
from app.schemas.json_data import JsonData
from app.schemas.json_error import JsonError

router = APIRouter()
logger = logging.getLogger(__name__)

actor_repository_dependency = Annotated[
    ActorsRepository, Depends(get_actors_repository)
]


@router.get("/actors", tags=["actors"])
async def get_actors(
    actor_repo: actor_repository_dependency,
    limit: int | None = Query(default=None, ge=1, description="Must be >= 1"),
) -> JsonData[ActorRead]:
    """
    Endpoint to retrieve a list of actors from the database.

    Args:
        actor_repo (ActorsRepository): The actors repository, injected by FastAPI's dependency system.
        limit (int, optional): Maximum number of actors to return.
    """
    rows = await actor_repo.get_all_actors(limit=limit)
    actor = [ActorRead.model_validate(row) for row in rows]

    return JsonData(data=actor)


@router.get("/actors/{actor_id}", tags=["actors"])
async def get_actor_by_id(
    actor_id: int,
    actor_repo: actor_repository_dependency,
    response: Response,
) -> JsonError[str] | JsonData[ActorRead]:
    """
    Endpoint to retrieve an actor by their ID.

    Args:
        actor_id (int): The ID of the actor to retrieve.
        actor_repo (ActorsRepository): The actors repository, injected by FastAPI's dependency system.
        response (Response): Response object that stores the response from the API.
    """
    row = await actor_repo.get_actor_by_id(actor_id=actor_id)

    if row is None:
        response.status_code = status.HTTP_404_NOT_FOUND
        logger.error(f"Error fetching actor with ID: {actor_id}. Actor not found.")
        return JsonError(error={"message": f"Actor with ID: {actor_id} not found"})

    actor = [ActorRead.model_validate(row)]
    return JsonData(data=actor)
