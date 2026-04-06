from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
import models
import schemas 

router = APIRouter(prefix="/metiers", tags=["Métiers"])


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


@router.get("/", response_model=List[schemas.MetierResume])
def liste_metiers(
    filiere:   Optional[str] = Query(None, description="Sigle de la filière : GLAR, RT ou RH"),
    categorie: Optional[str] = Query(None, description="Catégorie du métier"),
    niveau:    Optional[str] = Query(None, description="debutant | intermediaire | avance"),
    q:         Optional[str] = Query(None, description="Recherche texte libre"),
    db: Session = Depends(get_db)
):
    query = db.query(models.Metier)

    if filiere:
        f = db.query(models.Filiere).filter(models.Filiere.sigle == filiere.upper()).first()
        if f:
            query = query.filter(models.Metier.filiere_id == f.id)

    if categorie:
        query = query.filter(models.Metier.categorie.ilike(f"%{categorie}%"))

    if niveau:
        query = query.filter(models.Metier.niveau == niveau)

    if q:
        like = f"%{q}%"
        query = query.filter(
            models.Metier.titre.ilike(like) |
            models.Metier.description.ilike(like) |
            models.Metier.categorie.ilike(like)
        )

    metiers = query.all()
    return [_metier_to_resume(m, db) for m in metiers]


@router.get("/{slug}", response_model=schemas.MetierDetail)
def detail_metier(slug: str, db: Session = Depends(get_db)):
    metier = db.query(models.Metier).filter(models.Metier.slug == slug).first()

    if not metier:
        raise HTTPException(status_code=404, detail="Métier non trouvé")

    vue = models.Vue(metier_id=metier.id)
    db.add(vue)
    db.commit()

    competences = db.query(models.Competence).filter(models.Competence.metier_id == metier.id).all()
    nb_vues     = db.query(models.Vue).filter(models.Vue.metier_id == metier.id).count()

    return schemas.MetierDetail(
        id          = metier.id,
        slug        = metier.slug,
        titre       = metier.titre,
        categorie   = metier.categorie,
        description = metier.description,
        icone       = metier.icone,
        couleur     = metier.couleur,
        salaire     = metier.salaire,
        secteurs    = metier.secteurs,
        niveau      = metier.niveau,
        nb_vues     = nb_vues,
        competences = [schemas.CompetenceSchema(id=c.id, nom=c.nom) for c in competences]
    )
