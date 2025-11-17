from typing import List, Optional
from .session import SessionLocal
from .models import (
    Sobregrupo, Grupo, Subgrupo, UnidadMedida,
    ManoDeObra, GrupoMaterial, Material, subgrupo_mano_obra
)


class DatabaseManager:
    def __init__(self) -> None:
        self.session = SessionLocal()
        
    def close(self):
        self.session.close()
    
    # Sobregrupo Operations
    def create_sobregrupo(self, name: str) -> Sobregrupo:
        sobregrupo = Sobregrupo(
            name=name
        )
        self.session.add(sobregrupo)
        self.session.commit()
        self.session.refresh(sobregrupo)
        return sobregrupo
    
    def get_sobregrupos(self) -> List[Sobregrupo]:
        return self.session.query(Sobregrupo).all()
    
    def get_sobregrupos_by_id(self) -> Optional[Sobregrupo]:
        return self.session.get(Sobregrupo, id)
    
    # Grupo operations
    def create_grupo(self, name: str, precio: float, sobregrupo_id: int) -> Grupo:
        grupo = Grupo(
            name=name,
            precio=precio,
            sobregrupo_id=sobregrupo_id
        )
        self.session.add(grupo)
        self.session.commit()
        self.session.refresh(grupo)
        return grupo
    
    def get_grupo_by_sobregrupo(self, sobregrupo_id: int) -> List[Grupo]:
        return self.session.query(Grupo).filter(Grupo.sobregrupo_id == sobregrupo_id).all()
    
    # Subgrupo operations
    def create_subgrupo(self, name: str, grupo_id: int, unidad_medida_id: int) -> Subgrupo:
        subgrupo = Subgrupo(
            name=name, 
            grupo_id=grupo_id, 
            unidad_medida_id=unidad_medida_id
        )
        self.session.add(subgrupo)
        self.session.commit()
        self.session.refresh(subgrupo)
        return subgrupo
    
    def add_mano_obra_to_subgrupo(self, subgrupo_id: int, mano_obra_id: int) -> bool:
        subgrupo = self.session.query(Subgrupo).filter(Subgrupo.id == subgrupo_id).first()
        mano_obra = self.session.query(ManoDeObra).filter(ManoDeObra.id == mano_obra_id).first()
        
        if subgrupo and mano_obra:
            subgrupo.manos_obra.append(mano_obra)
            self.session.commit()
            return True
        return False
    
    # Unidades de Medida Operations
    def create_unidad_medida(self, unidad: str) -> UnidadMedida:
        unidad_medida = UnidadMedida(
            unidad=unidad
        )
        self.session.add(unidad_medida)
        self.session.commit()
        self.session.refresh(unidad_medida)
        return unidad_medida
    
    def get_unidades_medida(self) -> List[UnidadMedida]:
        return self.session.query(UnidadMedida).all()
    
    # Mano de Obra operations
    def create_mano_obra(self, clasificacion: str, costo: float) -> ManoDeObra:
        mano_obra = ManoDeObra(
            clasificacion=clasificacion, 
            costo=costo
        )
        self.session.add(mano_obra)
        self.session.commit()
        self.session.refresh(mano_obra)
        return mano_obra
    
    def get_manos_obra(self) -> List[ManoDeObra]:
        return self.session.query(ManoDeObra).all()
    
    # Grupo materiales operations
    def create_grupo_material(self, name: str) -> GrupoMaterial:
        grupo_material = GrupoMaterial(
            name=name
        )
        self.session.add(grupo_material)
        self.session.commit()
        self.session.refresh(grupo_material)
        return grupo_material
    
    def get_grupos_materiales(self) -> List[GrupoMaterial]:
        return self.session.query(GrupoMaterial).all()
    
    # Materiales operations
    def create_material(self, codigo: str, costo: float, unidad_medida_id: int, grupo_material_id: int) -> Material:
        material = Material(
            codigo=codigo, 
            costo=costo, 
            unidad_medida_id=unidad_medida_id, 
            grupo_material_id=grupo_material_id
        )
        self.session.add(material)
        self.session.commit()
        self.session.refresh(material)
        return material
    
    def get_materiales_by_grupo(self, grupo_material_id: int) -> List[Material]:
        return self.session.query(Material).filter(Material.grupo_material_id == grupo_material_id).all()
    
    # Get datos by joins
    def get_grupos_with_sobregrupo(self):
        return self.session.query(Grupo, Sobregrupo).join(Sobregrupo).all()
    
    def get_subgrupos(self):
        return self.session.query(Subgrupo, Grupo, UnidadMedida)\
            .join(Grupo)\
            .join(UnidadMedida)\
            .all()

