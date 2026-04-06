from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas

router = APIRouter(prefix="/stats", tags=["Statistiques"])


def _metier_to_resume(metier, db, nb_vues):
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


@router.get("/", response_model=schemas.StatsGlobales)
def stats_globales(db: Session = Depends(get_db)):
    nb_filieres = db.query(models.Filiere).filter(models.Filiere.actif == True).count()
    nb_metiers  = db.query(models.Metier).count()
    nb_vues     = db.query(models.Vue).count()

    top_ids = (
        db.query(models.Vue.metier_id, func.count(models.Vue.id).label("nb"))
        .group_by(models.Vue.metier_id)
        .order_by(func.count(models.Vue.id).desc())
        .limit(5)
        .all()
    )

    top_metiers = []
    for row in top_ids:
        m = db.query(models.Metier).filter(models.Metier.id == row.metier_id).first()
        if m:
            top_metiers.append(_metier_to_resume(m, db, row.nb))

    return schemas.StatsGlobales(
        nb_filieres = nb_filieres,
        nb_metiers  = nb_metiers,
        nb_vues     = nb_vues,
        top_metiers = top_metiers
    )
