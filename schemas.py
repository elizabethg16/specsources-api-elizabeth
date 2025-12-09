from pydantic import BaseModel, EmailStr
from typing import Optional

class SpectatorSourceBase(BaseModel):
   name: str
   email: EmailStr 

class SpectatorSourceCreate(SpectatorSourceBase):
    pass

class SpectatorSourceUpdate(SpectatorSourceBase):
    pass

class SpectatorSource(SpectatorSourceBase):   
    id: int

    class Config:
        orm_mode = True 
