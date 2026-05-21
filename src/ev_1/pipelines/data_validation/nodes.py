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

def validate_model_dataset(
    dataset_modelado: pd.DataFrame
) -> pd.DataFrame:
    """
    Validación final del dataset
    listo para machine learning.

    Verifica:
    - dimensiones
    - nulos
    - duplicados
    - tipos de datos
    - columnas numéricas
    """

    df = dataset_modelado.copy()

    # =================================
    # INFORMACIÓN GENERAL
    # =================================

    total_filas = len(df)
    total_columnas = len(df.columns)

    print("Filas:", total_filas)
    print("Columnas:", total_columnas)

    # =================================
    # DUPLICADOS
    # =================================

    duplicados = df.duplicated().sum()

    print("Duplicados:", duplicados)

    # =================================
    # NULOS
    # =================================

    nulls = df.isna().sum()

    print("\nValores nulos:")
    print(nulls)

    # =================================
    # TIPOS DE DATOS
    # =================================

    dtypes = df.dtypes.astype(str)

    print("\nTipos de datos:")
    print(dtypes)

    # =================================
    # COLUMNAS NUMÉRICAS
    # =================================

    numeric_cols = df.select_dtypes(
        include=["int64", "float64"]
    ).columns

    print("\nColumnas numéricas:")
    print(list(numeric_cols))

    # =================================
    # REPORTE FINAL
    # =================================

    reporte = pd.DataFrame({

        "columna": df.columns,

        "tipo_dato": [
            dtypes[col]
            for col in df.columns
        ],

        "valores_nulos": [
            nulls[col]
            for col in df.columns
        ]

    })

    reporte["total_filas"] = total_filas
    reporte["total_columnas"] = total_columnas
    reporte["duplicados"] = duplicados

    return reporte