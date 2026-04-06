from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class Filiere(Base):
    __tablename__ = "filieres"

    id          = Column(Integer, primary_key=True, index=True)
    sigle       = Column(String(10), unique=True, nullable=False)
    nom         = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    couleur     = Column(String(20), nullable=False, default="#00f5d4")
    icone       = Column(String(50), nullable=False, default="fas fa-code")
    numero      = Column(Integer, default=1)
    actif       = Column(Boolean, default=True)
    created_at  = Column(DateTime(timezone=True), server_default=func.now())

    metiers     = relationship("Metier", back_populates="filiere")


class Metier(Base):
    __tablename__ = "metiers"

    id          = Column(Integer, primary_key=True, index=True)
    slug        = Column(String(100), unique=True, nullable=False)
    titre       = Column(String(200), nullable=False)
    categorie   = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    icone       = Column(String(60), nullable=False)
    couleur     = Column(String(20), nullable=False)
    salaire     = Column(String(150))
    secteurs    = Column(Text)
    niveau      = Column(String(20), default="intermediaire")
    filiere_id  = Column(Integer, ForeignKey("filieres.id"))
    created_at  = Column(DateTime(timezone=True), server_default=func.now())

    filiere     = relationship("Filiere", back_populates="metiers")
    competences = relationship("Competence", back_populates="metier")
    vues        = relationship("Vue", back_populates="metier")


class Competence(Base):
    __tablename__ = "competences"

    id         = Column(Integer, primary_key=True, index=True)
    nom        = Column(String(100), nullable=False)
    metier_id  = Column(Integer, ForeignKey("metiers.id"))

    metier     = relationship("Metier", back_populates="competences")


class Vue(Base):
    __tablename__ = "vues"

    id         = Column(Integer, primary_key=True, index=True)
    metier_id  = Column(Integer, ForeignKey("metiers.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    metier     = relationship("Metier", back_populates="vues")
