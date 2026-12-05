from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class FilmByActorID(BaseModel):
    """Schema for reading film data by actor ID"""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        from_attributes=True,
    )

    first_name: str
    last_name: str
    film_id: int
    title: str
    description: str | None