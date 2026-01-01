from typing import Optional
from sqlmodel import Field, SQLModel
from datetime import date

class LegislativeFile(SQLModel, table=True):
    __tablename__ = "legislative_file"
    id: Optional[int] = Field(default=None, primary_key=True)
    nor_code: Optional[str] = Field(default=None)
    title: str
    normalized_title: Optional[str] = Field(default=None)
    # timestamps usually handled by DB defaults, but good to have in model if reading

class Amendment(SQLModel, table=True):
    __tablename__ = "amendment"
    id: Optional[int] = Field(default=None, primary_key=True)
    legislative_file_id: Optional[int] = Field(default=None, foreign_key="legislative_file.id")
    numero: Optional[str]
    objet: Optional[str]
    dispositif: Optional[str]
    sort: Optional[str]
    date_depot: Optional[date]

class QuestionParlementaire(SQLModel, table=True):
    __tablename__ = "question_parlementaire"
    id: Optional[int] = Field(default=None, primary_key=True)
    numero: Optional[str]
    question_texte: Optional[str]
    reponse_texte: Optional[str]
    date_question: Optional[date]
    actor_uid: Optional[str] = Field(default=None, foreign_key="actor.uid")

class Actor(SQLModel, table=True):
    __tablename__ = "actor"
    uid: str = Field(primary_key=True)
    nom: str
    prenom: str
    civ: Optional[str]

class AmendmentAuthor(SQLModel, table=True):
    __tablename__ = "amendment_author"
    id: Optional[int] = Field(default=None, primary_key=True)
    amendment_id: int = Field(foreign_key="amendment.id")
    actor_uid: Optional[str] = Field(foreign_key="actor.uid")
    # ... other fields ignored for MVP model


class SearchResult(SQLModel):
    title: str
    snippet: str
    source_type: str
    source_id: str

