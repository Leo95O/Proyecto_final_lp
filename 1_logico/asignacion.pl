% =========================================================================
% MODULO 1: PARADIGMA LOGICO (SWI-Prolog)
% Sistema de Seleccion de Equipos de Proyecto
% =========================================================================

% 1. BASE DE CONOCIMIENTOS (HECHOS)
% empleado(Nombre, Nivel).
empleado(carlos, senior).
empleado(ana, junior).
empleado(luis, senior).
empleado(maria, junior).
empleado(pedro, senior).

% habilidad(Nombre, Tecnologia).
habilidad(carlos, python).
habilidad(carlos, sql).
habilidad(ana, python).
habilidad(ana, html).
habilidad(luis, java).
habilidad(luis, sql).
habilidad(maria, html).
habilidad(maria, javascript).
habilidad(pedro, python).
habilidad(pedro, javascript).

% disponible(Nombre, HorasSemanales).
disponible(carlos, 25).
disponible(ana, 30).
disponible(luis, 10).
disponible(maria, 35).
disponible(pedro, 20).

% proyecto_requiere(Proyecto, Tecnologia, HorasMinimas).
proyecto_requiere(app_ventas, python, 20).
proyecto_requiere(portal_web, javascript, 20).

% 2. REGLAS LOGICAS
% Un empleado es elegible para un proyecto si tiene la tecnologia requerida
% y cuenta con al menos las horas minimas disponibles.
elegible_proyecto(Empleado, Proyecto) :-
    proyecto_requiere(Proyecto, Tecnologia, HorasMin),
    habilidad(Empleado, Tecnologia),
    disponible(Empleado, HorasDisp),
    HorasDisp >= HorasMin.

% Un candidato es lider ideal si es elegible y ademas tiene nivel senior.
lider_ideal(Empleado, Proyecto) :-
    elegible_proyecto(Empleado, Proyecto),
    empleado(Empleado, senior).

% 3. PROGRAMA PRINCIPAL (Consultas automaticas en consola)
:- initialization(main).

main :-
    writeln('=== PARADIGMA LOGICO: SELECCION DE EQUIPOS ==='), nl,

    findall(E, elegible_proyecto(E, app_ventas), ListaVentas),
    format('Candidatos elegibles para app_ventas: ~w~n', [ListaVentas]),

    findall(L, lider_ideal(L, app_ventas), LiderVentas),
    format('Lider senior ideal para app_ventas: ~w~n~n', [LiderVentas]),

    findall(E2, elegible_proyecto(E2, portal_web), ListaWeb),
    format('Candidatos elegibles para portal_web: ~w~n', [ListaWeb]),

    findall(L2, lider_ideal(L2, portal_web), LiderWeb),
    format('Lider senior ideal para portal_web: ~w~n', [LiderWeb]),

    halt.