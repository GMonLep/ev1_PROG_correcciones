"""
This is a boilerplate pipeline 'data_ingestion'
generated using Kedro 1.3.0
"""
import pandas as pd

def generar_reporte_dataset(df, nombre_dataset):

    reporte = []

    # -----------------------------------
    # INFORMACIÓN GENERAL
    # -----------------------------------

    reporte.append(f"\n{'='*50}")
    reporte.append(f"DATASET: {nombre_dataset}")
    reporte.append(f"{'='*50}")

    reporte.append(f"\nShape: {df.shape}")

    # -----------------------------------
    # TIPOS DE DATOS
    # -----------------------------------

    reporte.append("\nTipos de datos:")
    reporte.append(str(df.dtypes))

    # -----------------------------------
    # VALORES NULOS
    # -----------------------------------

    reporte.append("\nValores nulos:")
    reporte.append(str(df.isnull().sum()))

    # -----------------------------------
    # DUPLICADOS
    # -----------------------------------

    duplicados = df.duplicated().sum()

    reporte.append(f"\nDuplicados: {duplicados}")

    # -----------------------------------
    # PRIMERAS FILAS
    # -----------------------------------

    reporte.append("\nPrimeras filas:")
    reporte.append(str(df.head()))

    # -----------------------------------
    # DESCRIPCIÓN ESTADÍSTICA
    # -----------------------------------

    reporte.append("\nDescripción estadística:")
    reporte.append(str(df.describe(include="all")))

    return "\n".join(reporte)


def generar_diagnostico_inicial(
    pacientes,
    consultas,
    medicamentos,
    examenes
):

    reportes = []

    reportes.append(
        generar_reporte_dataset(
            pacientes,
            "PACIENTES"
        )
    )

    reportes.append(
        generar_reporte_dataset(
            consultas,
            "CONSULTAS"
        )
    )

    reportes.append(
        generar_reporte_dataset(
            medicamentos,
            "MEDICAMENTOS"
        )
    )

    reportes.append(
        generar_reporte_dataset(
            examenes,
            "EXAMENES"
        )
    )

    reporte_final = "\n\n".join(reportes)

    return reporte_final