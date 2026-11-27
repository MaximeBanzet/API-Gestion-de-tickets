from pydantic import BaseModel, Field
from datetime import date

class Ticket(BaseModel):
    ticket_id: str = Field(min_length= 1)
    title: str = Field(min_length= 5, max_length= 150)
    description: str = Field(min_length= 20, max_length= 5000)
    requester: str = Field(min_length= 1)
    departement: str = Field(min_length= 1)



