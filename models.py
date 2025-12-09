from sqlalchemy import Column, Integer, String
from database import Base
import schemas

class SpectatorSource(Base):
   __tablename__ = "SpectatorSources"

   id = Column(Integer, primary_key=True, index=True)
   name = Column(String(100), nullable=False)    
   email = Column(String(100), unique=True, nullable=False)

   def __repr__(self):
       return f"<SpectatorSource(id={self.id}, name='{self.name}', email='{self.email}')>"