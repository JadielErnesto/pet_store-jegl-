from typing import List
from domain import Dueño, TipoMascota

class ServicioMascotas:
    def __init__(self, dueños: List[Dueño]):
        self.dueños = dueños

    def consultar_todas_las_mascotas(self):
        """Recorre todos los dueños y aplana la lista de mascotas."""
        todas_las_mascotas = [
            mascota
            for dueño in self.dueños
            for mascota in dueño.mascotas
        ]
        return todas_las_mascotas

    def consultar_dueños_solo_perros(self):
        """
        Encuentra dueños que tienen al menos una mascota y todas sus
        mascotas son perros.
        """
        dueños_con_solo_perros = [
            dueño
            for dueño in self.dueños
            if dueño.mascotas and all(m.tipo == TipoMascota.PERRO for m in dueño.mascotas)
        ]
        return dueños_con_solo_perros

    def consultar_dueños_solo_gatos(self):
        """
        Encuentra dueños que tienen al menos una mascota y todas sus
        mascotas son gatos.
        """
        dueños_con_solo_gatos = [
            dueño
            for dueño in self.dueños
            if dueño.mascotas and all(m.tipo == TipoMascota.GATO for m in dueño.mascotas)
        ]
        return dueños_con_solo_gatos

    def consultar_todos_los_dueños(self):
        """Devuelve la lista completa de dueños."""
        return self.dueños
