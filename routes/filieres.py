from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
import models
import schemas  


router = APIRouter(prefix="/filieres", tags=["Filières"])


def _metier_to_resume(metier, db):
    nb_vues     = db.query(models.Vue).filter(models.Vue.metier_id == metier.id).count()
    competences = db.query(models.Competence).filter(models.Competence.metier_id == metier.id).all()
    return schemas.MetierResume(
        id          = metier.id,
        slug        = metier.slug,
        titre       = metier.titre,
        categorie   = metier.categorie,
        description = metier.description,
        icone       = metier.icone,
        couleur     = metier.couleur,
        niveau      = metier.niveau,
        nb_vues     = nb_vues,
        competences = [schemas.CompetenceSchema(id=c.id, nom=c.nom) for c in competences]
    )


@router.get("/", response_model=List[schemas.FiliereResume])
def liste_filieres(db: Session = Depends(get_db)):
    filieres = (
        db.query(models.Filiere)
        .filter(models.Filiere.actif == True)
        .order_by(models.Filiere.numero)
        .all()
    )
    resultat = []
    for f in filieres:
        nb = db.query(models.Metier).filter(models.Metier.filiere_id == f.id).count()
        resultat.append(schemas.FiliereResume(
            id=f.id, sigle=f.sigle, nom=f.nom,
            couleur=f.couleur, icone=f.icone,
            numero=f.numero, nb_metiers=nb
        ))
    return resultat


@router.get("/{sigle}", response_model=schemas.FiliereDetail)
def detail_filiere(sigle: str, db: Session = Depends(get_db)):
    filiere = (
        db.query(models.Filiere)
        .filter(models.Filiere.sigle == sigle.upper(), models.Filiere.actif == True)
        .first()
    )
    if not filiere:
        raise HTTPException(status_code=404, detail="Filière non trouvée")

    metiers = db.query(models.Metier).filter(models.Metier.filiere_id == filiere.id).all()

    return schemas.FiliereDetail(
        id          = filiere.id,
        sigle       = filiere.sigle,
        nom         = filiere.nom,
        description = filiere.description,
        couleur     = filiere.couleur,
        icone       = filiere.icone,
        numero      = filiere.numero,
        metiers     = [_metier_to_resume(m, db) for m in metiers]
    )
