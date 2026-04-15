from pydantic import BaseModel

class CourseCreate(BaseModel):
    title: str
    description: str | None = None
    instructor: str
    price: float

class CourseResponse(BaseModel):
    id: int
    title: str
    description: str | None = None
    instructor: str
    price: float

    class Config:
        from_attributes = True