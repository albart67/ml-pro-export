from datetime import datetime, timezone
from typing import Annotated

from fastapi import FastAPI, Depends, HTTPException, status, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase, relationship
from pydantic import BaseModel, ConfigDict, Field

DATABASE_URL = "sqlite:///./bibliotheque.db"

engine = create_engine(DATABASE_URL,
                        connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

class Auteur(Base):
    __tablename__ = "auteurs"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False, index=True)
    biographie = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    livres = relationship("Livre", back_populates="auteur", cascade="all, delete-orphan")

class Livre(Base):
    __tablename__ = "livres"

    id = Column(Integer, primary_key=True, index=True)
    titre = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=True)
    annee_publication = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    auteur_id = Column(Integer, ForeignKey("auteurs.id"), nullable=False)
    auteur = relationship("Auteur", back_populates="livres")

Base.metadata.create_all(bind=engine)

class AuteurCreate(BaseModel):
    nom: str = Field(..., min_length=1, max_length=100, description="Le nom de l'auteur")
    biographie: str | None = Field(None, description="La biographie de l'auteur")

class AuteurUpdate(BaseModel):
    nom: str | None = Field(None, min_length=1, max_length=100, description="Le nom de l'auteur")
    biographie: str | None = Field(None, description="La biographie de l'auteur")

class LivreSimple(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    titre: str
    description: str | None
    annee_publication: int | None
    auteur_id: int
    created_at: datetime

class AuteurResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nom: str
    biographie: str | None
    created_at: datetime
    livres: list["LivreSimple"]

class LivreCreate(BaseModel):
    titre: str = Field(..., min_length=1, max_length=200, description="Le titre du livre")
    description: str | None = Field(None, description="Résumé ou description du livre")
    annee_publication: int | None = Field(None, ge=1000, le=2100, description="L'année entre 1000 et 2100")
    auteur_id: int

class LivreUpdate(BaseModel):
    titre: str  | None = Field(None, min_length=1, max_length=200, description="Le titre du livre")
    description: str | None = Field(None, description="Résumé ou description du livre")
    annee_publication: int | None = Field(None, ge=1000, le=2100, description="L'année entre 1000 et 2100")

class LivreResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    titre: str
    description: str | None
    annee_publication: int | None
    created_at: datetime
    auteur: int
    
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI(
    title="Bibliothèque API",
    description="API CRUD pour gérer une bibliothèque de livres",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
)

@app.get("/")
def root():
    return {"message": "Bienvenue à la Bibliothèque API!"}


@app.post("/auteurs/", response_model=AuteurResponse, status_code=status.HTTP_201_CREATED)
def create_auteur(auteur: AuteurCreate, db: Annotated[Session, Depends(get_db)]):
    db_auteur = Auteur(**auteur.model_dump())
    db.add(db_auteur)
    db.commit()
    db.refresh(db_auteur)
    return db_auteur


@app.get("/auteurs/", response_model=list[AuteurResponse])
def lister_auteurs(db: Annotated[Session, Depends(get_db)],
                   search: str | None = Query(None),
                   limit: int = Query(10, ge=1, le=100),
                   offset: int = Query(0, ge=0)
                   ):
    query = db.query(Auteur)
    if search:
        query = query.filter(Auteur.nom.ilike(f"%{search}%"))
    return query.offset(offset).limit(limit).all()


@app.get("/auteurs/ {auteur_id}", response_model=AuteurResponse)
def obtenir_auteur(auteur_id: int, db: Annotated[Session, Depends(get_db)]):
    auteur = db.query(Auteur).filter(Auteur.id == auteur_id).first()
    if not auteur:
        raise HTTPException(status_code=404, detail="Auteur non trouvé")
    return auteur

@app.put("/auteurs/{auteur_id}", response_model=AuteurResponse)
def modifier_auteur(auteur_id: int, 
                    update: AuteurUpdate, 
                    db: Annotated[Session, Depends(get_db)]):
    auteur = db.query(Auteur).filter(Auteur.id == auteur_id).first()
    if not auteur:
        raise HTTPException(status_code=404, detail="Auteur non trouvé")
    for key, value in update.model_dump(exclude_unset=True).items():
        setattr(auteur, key, value)
    db.commit()
    db.refresh(auteur)
    return auteur

@app.delete("/auteurs/{auteur_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_auteur(auteur_id: int, db: Annotated[Session, Depends(get_db)]):
    auteur = db.query(Auteur).filter(Auteur.id == auteur_id).first()
    if not auteur:
        raise HTTPException(status_code=404, detail="Auteur non trouvé")
    db.delete(auteur)
    db.commit()
