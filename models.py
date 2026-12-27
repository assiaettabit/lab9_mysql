from sqlalchemy import (create_engine, Column, Integer, String,
                        ForeignKey, Date, Numeric)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

engine = create_engine("mysql+pymysql://root:assia%402007@localhost/universite")
Session = sessionmaker(bind=engine)
Base = declarative_base()

class Etudiant(Base):
    __tablename__ = "etudiant"
    id = Column(Integer, primary_key=True)
    nom = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    inscriptions = relationship("Inscription", back_populates="etudiant")

class Professeur(Base):
    __tablename__ = "professeur"
    id = Column(Integer, primary_key=True)
    nom = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    departement = Column(String(50), nullable=False)
    enseignements = relationship("Enseignement", back_populates="professeur")

class Cours(Base):
    __tablename__ = "cours"
    id = Column(Integer, primary_key=True)
    titre = Column(String(100), nullable=False)
    code = Column(String(10), nullable=False, unique=True)
    credits = Column(Integer, nullable=False)
    inscriptions = relationship("Inscription", back_populates="cours")
    enseignements = relationship("Enseignement", back_populates="cours")
    examens = relationship("Examen", back_populates="cours")

class Enseignement(Base):
    __tablename__ = "enseignement"
    cours_id = Column(Integer, ForeignKey("cours.id"), primary_key=True)
    professeur_id = Column(Integer, ForeignKey("professeur.id"), primary_key=True)
    annee = Column(Integer)
    cours = relationship("Cours", back_populates="enseignements")
    professeur = relationship("Professeur", back_populates="enseignements")

class Inscription(Base):
    __tablename__ = "inscription"
    etudiant_id = Column(Integer, ForeignKey("etudiant.id"), primary_key=True)
    cours_id = Column(Integer, ForeignKey("cours.id"), primary_key=True)
    note = Column(Numeric(3, 1))
    etudiant = relationship("Etudiant", back_populates="inscriptions")
    cours = relationship("Cours", back_populates="inscriptions")

class Examen(Base):
    __tablename__ = "examen"
    id = Column(Integer, primary_key=True)
    cours_id = Column(Integer, ForeignKey("cours.id"), nullable=False)
    date_examen = Column(Date, nullable=False)
    type = Column(String(50))
    cours = relationship("Cours", back_populates="examens")