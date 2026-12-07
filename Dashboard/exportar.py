"""Ejecutar al final del notebook con %run -i Dashboard/exportar.py."""
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
import pandas as pd


def comparar(obtenido, esperado):
    np.testing.assert_allclose(np.asarray(obtenido, dtype=float), np.asarray(esperado, dtype=float))


def exportar_dashboard():
    evolucion = gasto_por_km[["gasto_actualizado_ars", "km_registrados", "ars_por_km"]].copy()
    for campo, etiqueta in [("km_registrados", "km"), ("gasto_actualizado_ars", "gasto")]:
        evolucion["indice_" + etiqueta] = 100 * evolucion[campo] / evolucion.loc[2023, campo]
        evolucion["variacion_" + etiqueta] = evolucion[campo].pct_change(fill_method=None)
    evolucion["variacion_ars_km"] = evolucion["ars_por_km"].pct_change(fill_method=None)
    evolucion = evolucion.join(resumen_combustible[["importe_ponderado", "litros_con_precio", "litros_cargados"]])

    aportes = aporte_por_km.sort_values("diferencia_ars_km", ascending=False)
    pasos = pd.concat([
        pd.Series({"S1 2025": evolucion.loc[2025, "ars_por_km"]}),
        aportes["diferencia_ars_km"],
    ])
    cascada = pasos.rename_axis("paso").reset_index(name="ars_por_km")
    cascada["orden"] = range(1, len(cascada) + 1)
    comparar(pasos.sum(), evolucion.loc[2026, "ars_por_km"])

    rutas = viajes_por_base[["id_viaje", "base_origen", "km_sin_carga"]]
    unidades = viajes_carga.merge(rutas, on="id_viaje", validate="one_to_one")
    validos = unidades["carga_total_kg"].ge(0) & unidades["capacidad_carga_kg"].gt(0)
    unidades["kg_transportados"] = unidades["carga_total_kg"].where(validos)
    unidades["kg_capacidad"] = unidades["capacidad_carga_kg"].where(validos)
    grupos = ["año", "base_origen", "categoria", "id_vehiculo"]
    uso = unidades.groupby(grupos, dropna=False).agg(
        viajes=("id_viaje", "size"), km_registrados=("km_numericos", "sum"),
        km_sin_carga=("km_sin_carga", "sum"), kg_transportados=("kg_transportados", "sum"),
        kg_capacidad=("kg_capacidad", "sum")
    ).reset_index()
    campos = ["viajes", "km_registrados", "km_sin_carga"]
    comparar(uso.groupby("año")[campos].sum(), actividad_semestral.loc[[2025, 2026], campos])
    pesos = ["kg_transportados", "kg_capacidad"]
    comparar(uso.groupby(["año", "categoria"])[pesos].sum(), resumen_capacidad[pesos])

    tecnico = disponibilidad[["horas_programadas", "horas_inmovilizadas"]].join(
        resumen_puntualidad[["En término", "Total programadas"]]
    ).rename(columns={"En término": "preventivos_en_termino", "Total programadas": "preventivos_programados"})
    horas = disponibilidad[estados_inmoviles].rename_axis(columns="estado").stack().rename("horas").reset_index()
    entregas_cruzadas = entregas_ruta.merge(entregas_taller[["id_entrega", "grupo"]],
                                              on="id_entrega", validate="one_to_one")
    servicio = entregas_cruzadas.groupby(["año", "recorrido_normalizado", "grupo"], dropna=False).agg(
        entregas_evaluables=("id_entrega", "size"), entregas_en_plazo=("en_plazo", "sum")
    ).reset_index()
    conteos = ["entregas_evaluables", "entregas_en_plazo"]
    comparar(servicio.groupby("año")[conteos].sum(), resumen_entregas[conteos])
    comparar(servicio.groupby(["año", "grupo"])[conteos].sum(),
                               resumen_taller[["entregas", "entregas_en_plazo"]])

    hojas = {"Evolucion": evolucion.reset_index(), "Cascada": cascada, "Utilizacion": uso,
             "Tecnico": tecnico.reset_index(), "Inmovilizacion": horas, "Entregas": servicio}
    destino = Path("Dashboard/Fuente_flota.xlsx")
    with TemporaryDirectory(dir=destino.parent) as temporal:
        archivo = Path(temporal) / destino.name
        with pd.ExcelWriter(archivo, engine="openpyxl") as libro:
            for nombre, datos in hojas.items():
                datos.to_excel(libro, sheet_name=nombre, index=False)
        archivo.replace(destino)
    print("Fuente verificada:", destino.resolve())


exportar_dashboard()
