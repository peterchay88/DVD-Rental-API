from typing import Protocol

from app.models import ActorTable


class ActorsRepositoryProtocol(Protocol):

    async def get_all_actors(
            self,
            limit: int | None = None
    ) -> list[ActorTable] | None:
        ...

    async def get_actor_by_id(
            self,
            actor_id: int
    ) -> ActorTable | None:
        ...
