from sqlalchemy import Column, Integer, String, Date, Boolean
from .database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String)
    interaction_type = Column(String)
    date = Column(Date)
    sentiment = Column(String)
    brochures_shared = Column(Boolean)
