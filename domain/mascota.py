from enum import Enum

class TipoMascota(Enum):
    PERRO = "perro"
    GATO = "gato"
    REPTIL = "reptil"
    AVE = "ave"

class GeneroMascota(Enum):
    MACHO = "niño"
    HEMBRA = "niña"

class Mascota:
    def __init__(self, nombre: str, tipo: TipoMascota, edad: int, genero: GeneroMascota):
        self.nombre = nombre
        self.tipo = tipo
        self.edad = edad
        self.genero = genero

    def __repr__(self):
        return f"Mascota(nombre='{self.nombre}', tipo='{self.tipo.value}', edad={self.edad})"
