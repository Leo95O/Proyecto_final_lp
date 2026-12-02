# Sistema de Selección y Evaluación de Equipos para Proyectos de Software

Proyecto final desarrollado para el curso **Lenguajes de Programación**. El sistema resuelve la asignación y evaluación de programadores a proyectos de software aplicando tres paradigmas de programación:

1. **Paradigma Lógico (`1_logico/asignacion.pl`):** Implementado en SWI-Prolog para inferir qué programadores cumplen con las habilidades técnicas y disponibilidad requeridas por cada proyecto mediante hechos y reglas.
2. **Paradigma Funcional (`2_funcional/calculos.py`):** Implementado en Python aplicando funciones puras, estructuras inmutables (`tuple`), `filter()`, `map()` y `lambda` para calcular costos semanales y presupuestos sin modificar los datos originales.
3. **Paradigma Multiparadigma (`3_multiparadigma/gestion.py`):** Implementado en Python combinando Programación Orientada a Objetos (clases, herencia y polimorfismo) con estructuras de datos (listas y diccionarios) para emitir reportes consolidados en consola.

## Cómo ejecutar cada módulo
* **Módulo Lógico:** Abrir `1_logico/asignacion.pl` en SWI-Prolog (o SWISH online) y ejecutar el programa.
* **Módulo Funcional:** Ejecutar en terminal: `python 2_funcional/calculos.py`
* **Módulo Multiparadigma:** Ejecutar en terminal: `python 3_multiparadigma/gestion.py`