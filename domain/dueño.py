from typing import List, Optional
from .mascota import Mascota

class Dueño:
    def __init__(self, nombre: str, direccion: str, telefono: str, mascotas: Optional[List[Mascota]] = None):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        # Si no se provee una lista de mascotas, se inicializa como una lista vacía
        self.mascotas = mascotas or []

    def __repr__(self):
        return f"Dueño(nombre='{self.nombre}', mascotas={[m.nombre for m in self.mascotas]})"
