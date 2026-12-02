# =========================================================================
# MODULO 3: PARADIGMA MULTIPARADIGMA (POO + Estructuras de Datos en Python)
# Gestion de perfiles de desarrolladores y asignacion a proyectos
# =========================================================================

# 1. Programacion Orientada a Objetos (Herencia y Polimorfismo)
class Desarrollador:
    def __init__(self, nombre, habilidades, horas_disponibles):
        self.nombre = nombre
        self.habilidades = habilidades  # Lista de tecnologias
        self.horas_disponibles = horas_disponibles

    def calcular_tarifa_hora(self):
        return 0.0

    def obtener_rol(self):
        return "General"


class DesarrolladorJunior(Desarrollador):
    def calcular_tarifa_hora(self):
        return 22.0

    def obtener_rol(self):
        return "Junior"


class DesarrolladorSenior(Desarrollador):
    def calcular_tarifa_hora(self):
        return 45.0

    def obtener_rol(self):
        return "Senior"


# 2. Gestion con Estructuras de Datos (Listas y Diccionarios)
class GestorProyectos:
    def __init__(self):
        self.equipo = []

    def registrar_desarrollador(self, dev):
        self.equipo.append(dev)

    def generar_reporte_proyecto(self, nombre_proyecto, tech_requerida, horas_req):
        print(f"\n--- REPORTE DE ASIGNACION: {nombre_proyecto.upper()} ---")
        print(f"Requisito: {tech_requerida} | Minimo: {horas_req} hrs/sem")

        asignados = []
        for dev in self.equipo:
            if tech_requerida in dev.habilidades and dev.horas_disponibles >= horas_req:
                costo = dev.horas_disponibles * dev.calcular_tarifa_hora()
                asignados.append({
                    "nombre": dev.nombre,
                    "rol": dev.obtener_rol(),
                    "horas": dev.horas_disponibles,
                    "costo_semanal": costo
                })

        if not asignados:
            print("No hay desarrolladores disponibles que cumplan los requisitos.")
            return

        for item in asignados:
            print(f" * {item['nombre']} [{item['rol']}] -> {item['horas']} hrs | Costo: S/ {item['costo_semanal']:.2f}")


# 3. Ejecucion principal
if __name__ == "__main__":
    print("=== PARADIGMA MULTIPARADIGMA: GESTION DE PROYECTOS ===")
    gestor = GestorProyectos()

    gestor.registrar_desarrollador(DesarrolladorSenior("Carlos", ["python", "sql"], 25))
    gestor.registrar_desarrollador(DesarrolladorJunior("Ana", ["python", "html"], 30))
    gestor.registrar_desarrollador(DesarrolladorSenior("Luis", ["java", "sql"], 10))
    gestor.registrar_desarrollador(DesarrolladorJunior("Maria", ["html", "javascript"], 35))
    gestor.registrar_desarrollador(DesarrolladorSenior("Pedro", ["python", "javascript"], 20))

    gestor.generar_reporte_proyecto("App de Ventas", "python", 20)
    gestor.generar_reporte_proyecto("Portal Web Corporativo", "javascript", 20)