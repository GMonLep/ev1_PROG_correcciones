"""
This is a boilerplate pipeline 'data_validation'
generated using Kedro 1.3.0
"""
import pandas as pd

def validate_dataset(
    dataset_integrado: pd.DataFrame
) -> pd.DataFrame:
    """
    Valida integridad y calidad
    del dataset integrado.
    """

    # ---------------------------------
    # INFORMACIÓN GENERAL
    # ---------------------------------

    total_filas = len(dataset_integrado)
    total_columnas = len(dataset_integrado.columns)

    # ---------------------------------
    # NULOS POR COLUMNA
    # ---------------------------------

    nulls = dataset_integrado.isna().sum()

    # ---------------------------------
    # TIPOS DE DATOS
    # ---------------------------------

    dtypes = dataset_integrado.dtypes.astype(str)

    # ---------------------------------
    # DUPLICADOS
    # ---------------------------------

    duplicados = dataset_integrado.duplicated().sum()

    # ---------------------------------
    # CREAR REPORTE
    # ---------------------------------

    reporte = pd.DataFrame({

        "columna": dataset_integrado.columns,

        "tipo_dato": [
            dtypes[col]
            for col in dataset_integrado.columns
        ],

        "valores_nulos": [
            nulls[col]
            for col in dataset_integrado.columns
        ]

    })

    # ---------------------------------
    # MÉTRICAS GENERALES
    # ---------------------------------

    reporte["total_filas_dataset"] = total_filas
    reporte["total_columnas_dataset"] = total_columnas
    reporte["duplicados_dataset"] = duplicados

    # ---------------------------------
    # PRINTS
    # ---------------------------------

    print("Filas:", total_filas)
    print("Columnas:", total_columnas)
    print("Duplicados:", duplicados)

    return reporte