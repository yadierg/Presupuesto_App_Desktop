from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from .session import Base


# Table for many-to-many association between "Subgrupo Table" and "ManoDeObra table"
subgrupo_mano_obra = Table(
    'subgrupo_mano_obra',
    Base.metadata,
    Column(
        'subgrupo_id',
        Integer,
        ForeignKey('subgrupos.id')
    ),
    Column(
        'mano_obra_id',
        Integer,
        ForeignKey('manos_obra.id')
    )
)


class Sobregrupo(Base):
    __tablename__ = "sobregrupos"
    
    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )
    
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True
    )
    
    grupos: Mapped[List["Grupo"]] = relationship(
        "Grupo",
        back_populates="sobregrupo",
        cascade="all, delete-orphan"
    )
    
    def __repr__(self):
        return f"<Sobregrupo(id={self.id}, name='{self.name}')>"
    
    
class Grupo(Base):
    __tablename__ = "grupos"
    
    id: Mapped[int] = mapped_column(
        primary_key=True, 
        index=True
    )
    
    name: Mapped[str] = mapped_column(
        String(100), 
        nullable=False
    )
    
    precio: Mapped[float] = mapped_column(
        Numeric(10, 2), 
        nullable=False
    )
    
    sobregrupo_id: Mapped[int] = mapped_column(
        ForeignKey('sobregrupos.id'), 
        nullable=False
    )
    
    sobregrupo: Mapped["Sobregrupo"] = relationship(
        "Sobregrupo",
        back_populates="grupos"
    )
    
    subgrupos: Mapped[List["Subgrupo"]] = relationship(
        "Subgrupo", 
        back_populates="grupo", 
        cascade="all, delete-orphan"
    )
    
    def __repr__(self):
        return f"<Grupo(id={self.id}, name='{self.name}', precio={self.precio})>"
    

class Subgrupo(Base):
    __tablename__ = "subgrupos"
    
    id: Mapped[int] = mapped_column(
        primary_key=True, 
        index=True
    )
    
    name: Mapped[str] = mapped_column(
        String(100), 
        nullable=False
    )
    
    grupo_id: Mapped[int] = mapped_column(
        ForeignKey('grupos.id'), 
        nullable=False
    )
    
    unidad_medida_id: Mapped[int] = mapped_column(
        ForeignKey('unidades_medida.id'), 
        nullable=False
    )
    
    grupo: Mapped["Grupo"] = relationship(
        "Grupo", 
        back_populates="subgrupos"
    )
    
    unidad_medida: Mapped["UnidadMedida"] = relationship(
        "UnidadMedida", 
        back_populates="subgrupos"
    )
    
    manos_obra: Mapped[List["ManoDeObra"]] = relationship(
        "ManoDeObra",
        secondary=subgrupo_mano_obra,
        back_populates="subgrupos"
    )
    
    def __repr__(self):
        return f"<Subgrupo(id={self.id}, name='{self.name}')>"


class UnidadMedida(Base):
    __tablename__ = "unidades_medida"
    
    id: Mapped[int] = mapped_column(
        primary_key=True, 
        index=True
    )
    
    name: Mapped[str] =  mapped_column(
        String(50),
        nullable=False,
        unique=True
    )
    
    unidad: Mapped[str] = mapped_column(
        String(10), 
        nullable=False, 
        unique=True
    )
    
    subgrupos: Mapped[List["Subgrupo"]] = relationship(
        "Subgrupo", 
        back_populates="unidad_medida"
    )
    
    materiales: Mapped[List["Material"]] = relationship(
        "Material", 
        back_populates="unidad_medida"
    )
    
    def __repr__(self):
        return f"<UnidadMedida(id={self.id}, unidad='{self.unidad}')>"
    

class ManoDeObra(Base):
    __tablename__ = "manos_obra"
    
    id: Mapped[int] = mapped_column(
        primary_key=True, 
        index=True
    )
    
    clasificacion: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    
    costo: Mapped[float] = mapped_column(
        Numeric(10, 2), 
        nullable=False
    )
    
    subgrupos: Mapped[List["Subgrupo"]] = relationship(
        "Subgrupo",
        secondary=subgrupo_mano_obra,
        back_populates="manos_obra"
    )
    
    def __repr__(self):
        return f"<ManoDeObra(id={self.id}, clasificacion='{self.clasificacion}', costo={self.costo})>"
    

class GrupoMaterial(Base):
    __tablename__ = "grupos_materiales"
    
    id: Mapped[int] = mapped_column(
        primary_key=True, 
        index=True
    )
    
    name: Mapped[str] = mapped_column(
        String(100), 
        nullable=False, 
        unique=True
    )
    
    materiales: Mapped[List["Material"]] = relationship(
        "Material", 
        back_populates="grupo_material", 
        cascade="all, delete-orphan"
    )
    
    def __repr__(self):
        return f"<GrupoMaterial(id={self.id}, name='{self.name}')>"
    

class Material(Base):
    __tablename__ = "materiales"
    
    id: Mapped[int] = mapped_column(
        primary_key=True, 
        index=True
    )
    
    codigo: Mapped[str] = mapped_column(
        String(50), 
        nullable=False, 
        unique=True
    )
    
    costo: Mapped[float] = mapped_column(
        Numeric(10, 2), 
        nullable=False
    )
    
    unidad_medida_id: Mapped[int] = mapped_column(
        ForeignKey('unidades_medida.id'), 
        nullable=False
    )
    
    grupo_material_id: Mapped[int] = mapped_column(
        ForeignKey('grupos_materiales.id'), 
        nullable=False
    )
    
    unidad_medida: Mapped["UnidadMedida"] = relationship(
        "UnidadMedida", 
        back_populates="materiales"
    )
    
    grupo_material: Mapped["GrupoMaterial"] = relationship(
        "GrupoMaterial",
        back_populates="materiales"
    )
    
    def __repr__(self):
        return f"<Material(id={self.id}, codigo='{self.codigo}', costo={self.costo})>"