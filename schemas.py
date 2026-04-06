from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class CompetenceSchema(BaseModel):
    id:  int
    nom: str

    class Config:
        from_attributes = True


class MetierResume(BaseModel):
    id:          int
    slug:        str
    titre:       str
    categorie:   str
    description: str
    icone:       str
    couleur:     str
    niveau:      str
    nb_vues:     Optional[int] = 0
    competences: List[CompetenceSchema] = []

    class Config:
        from_attributes = True


class MetierDetail(BaseModel):
    id:          int
    slug:        str
    titre:       str
    categorie:   str
    description: str
    icone:       str
    couleur:     str
    salaire:     Optional[str]
    secteurs:    Optional[str]
    niveau:      str
    nb_vues:     Optional[int] = 0
    competences: List[CompetenceSchema] = []

    class Config:
        from_attributes = True


class FiliereResume(BaseModel):
    id:          int
    sigle:       str
    nom:         str
    couleur:     str
    icone:       str
    numero:      int
    nb_metiers:  Optional[int] = 0

    class Config:
        from_attributes = True


class FiliereDetail(BaseModel):
    id:          int
    sigle:       str
    nom:         str
    description: str
    couleur:     str
    icone:       str
    numero:      int
    metiers:     List[MetierResume] = []

    class Config:
        from_attributes = True


class StatsGlobales(BaseModel):
    nb_filieres: int
    nb_metiers:  int
    nb_vues:     int
    top_metiers: List[MetierResume] = []
