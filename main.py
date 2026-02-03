from domain import Mascota, Dueño, TipoMascota, GeneroMascota
from application import ServicioMascotas

def main():
    """
    Punto de entrada principal para demostrar los casos de uso.
    """
    # --- 1. Creación de datos de ejemplo (Mocks) ---

    # Mascotas
    mascota1 = Mascota(nombre="Fido", tipo=TipoMascota.PERRO, edad=5, genero=GeneroMascota.MACHO)
    mascota2 = Mascota(nombre="Misi", tipo=TipoMascota.GATO, edad=2, genero=GeneroMascota.HEMBRA)
    mascota3 = Mascota(nombre="Rex", tipo=TipoMascota.PERRO, edad=3, genero=GeneroMascota.MACHO)
    mascota4 = Mascota(nombre="Piolín", tipo=TipoMascota.AVE, edad=1, genero=GeneroMascota.MACHO)
    mascota5 = Mascota(nombre="Neko", tipo=TipoMascota.GATO, edad=4, genero=GeneroMascota.MACHO)
    mascota6 = Mascota(nombre="Luna", tipo=TipoMascota.GATO, edad=6, genero=GeneroMascota.HEMBRA)

    # Dueños
    # Dueño 1: Tiene solo perros
    dueño1 = Dueño(nombre="Juan Perez", direccion="Calle Falsa 123", telefono="555-1111", mascotas=[mascota1, mascota3])

    # Dueño 2: Tiene solo gatos
    dueño2 = Dueño(nombre="Ana Gomez", direccion="Avenida Siempreviva 742", telefono="555-2222", mascotas=[mascota2, mascota5, mascota6])

    # Dueño 3: Tiene mascotas mixtas (perro y ave)
    dueño3 = Dueño(nombre="Carlos Ruiz", direccion="Boulevard Roto 456", telefono="555-3333", mascotas=[mascota4])

    # Dueño 4: No tiene mascotas
    dueño4 = Dueño(nombre="Maria Rodriguez", direccion="Plaza Central 1", telefono="555-4444")
    
    # Lista completa de dueños
    lista_dueños = [dueño1, dueño2, dueño3, dueño4]

    # --- 2. Instanciación del servicio de aplicación ---
    servicio = ServicioMascotas(lista_dueños)

    # --- 3. Ejecución de los casos de uso y muestra de resultados ---

    print("--- CONSULTA: Todos los dueños ---")
    todos_los_dueños = servicio.consultar_todos_los_dueños()
    print(todos_los_dueños)
    print("-" * 30)

    print("--- CONSULTA: Todas las mascotas ---")
    todas_las_mascotas = servicio.consultar_todas_las_mascotas()
    print(todas_las_mascotas)
    print("-" * 30)

    print("--- CONSULTA: Dueños que solo tienen perros ---")
    dueños_solo_perros = servicio.consultar_dueños_solo_perros()
    print(dueños_solo_perros)
    print("-" * 30)

    print("--- CONSULTA: Dueños que solo tienen gatos ---")
    dueños_solo_gatos = servicio.consultar_dueños_solo_gatos()
    print(dueños_solo_gatos)
    print("-" * 30)


if __name__ == "__main__":
    main()
