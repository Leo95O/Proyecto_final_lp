# =========================================================================
# MODULO 2: PARADIGMA FUNCIONAL (Python)
# Calculo inmutable de disponibilidad y costos semanales de equipo
# =========================================================================
from functools import reduce

# Datos inmutables (Tuplas de tuplas): (Nombre, Nivel, HorasDisponibles, TarifaHora)
EQUIPO_BASE = (
    ("Carlos", "Senior", 25, 45.0),
    ("Ana", "Junior", 30, 22.0),
    ("Luis", "Senior", 10, 45.0),
    ("Maria", "Junior", 35, 22.0),
    ("Pedro", "Senior", 20, 45.0),
)

# 1. Funciones puras (no modifican variables externas)
def tiene_disponibilidad_minima(colaborador, horas_min=20):
    return colaborador[2] >= horas_min

def calcular_pago_semanal(colaborador):
    nombre, nivel, horas, tarifa = colaborador
    # Bono funcional del 10% si supera las 25 horas semanales
    subtotal = horas * tarifa
    total = subtotal * 1.10 if horas > 25 else subtotal
    return (nombre, nivel, round(total, 2))

def sumar_presupuesto(acumulado, registro_pago):
    return acumulado + registro_pago[2]

# 2. Flujo funcional mediante filter, map y reduce
if __name__ == "__main__":
    print("=== PARADIGMA FUNCIONAL: EVALUACION DE COSTOS ===")

    # Filtrar quienes tienen >= 20 horas sin alterar EQUIPO_BASE
    disponibles = tuple(filter(lambda c: tiene_disponibilidad_minima(c, 20), EQUIPO_BASE))

    # Transformar cada tupla en su calculo de pago semanal
    pagos_semanales = tuple(map(calcular_pago_semanal, disponibles))

    # Reducir la coleccion para obtener el costo total semanal del equipo
    costo_total = reduce(sumar_presupuesto, pagos_semanales, 0.0)

    print("\nColaboradores filtrados con disponibilidad suficiente:")
    for nombre, nivel, monto in pagos_semanales:
        print(f" - {nombre} ({nivel}): S/ {monto:.2f} / semana")

    print(f"\nPresupuesto semanal total estimado: S/ {costo_total:.2f}")