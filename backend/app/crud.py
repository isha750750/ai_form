from sqlalchemy.orm import Session
from . import models, schemas

def create_interaction(db: Session, interaction: schemas.InteractionSchema):
    db_interaction = models.Interaction(**interaction.dict())
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction
