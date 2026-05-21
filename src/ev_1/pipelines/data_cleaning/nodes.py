"""
This is a boilerplate pipeline 'data_cleaning'
generated using Kedro 1.3.0
"""
import pandas as pd
import numpy as np

##CONSULTAS
def clean_consultas(
    consultas: pd.DataFrame
) -> pd.DataFrame:
    """
    Limpieza de dataset de consultas médicas.

    Procesos realizados:
    - Conversión de tipos
    - Tratamiento de nulos
    - Normalización de strings
    - Tratamiento de outliers
    """

    df = consultas.copy()

    # ---------------------------------
    # ELIMINAR DUPLICADOS
    # ---------------------------------

    print("Filas originales:", len(df))
    duplicados = df.duplicated().sum()
    print("Duplicados detectados:", duplicados)
    df = df.drop_duplicates()
    # ---------------------------------
    # CONVERTIR TIPOS
    # ---------------------------------

    df["costo"] = pd.to_numeric(
        df["costo"],
        errors="coerce"
    )

    df["fecha"] = pd.to_datetime(
        df["fecha"],
        errors="coerce"
    )

    # ---------------------------------
    # COLUMNAS NUMÉRICAS
    # ---------------------------------

    numeric_cols = [
        col for col in
        df.select_dtypes(include=np.number).columns
        if "id" not in col.lower()
    ]

    # ---------------------------------
    # COLUMNAS STRING
    # ---------------------------------

    string_cols = df.select_dtypes(
        include=["object", "string"]
    ).columns

    # ---------------------------------
    # NULOS NUMÉRICOS
    # ---------------------------------

    for col in numeric_cols:

        mediana = df[col].median()

        if not pd.isna(mediana):
            df[col] = df[col].fillna(mediana)

    # ---------------------------------
    # NULOS STRING
    # ---------------------------------

    for col in string_cols:

        df[col] = df[col].fillna(
            "sin informacion"
        )

    # ---------------------------------
    # NORMALIZAR STRINGS
    # ---------------------------------

    for col in string_cols:

        df[col] = (
            df[col]
            .astype(str)
            .str.strip()
            .str.lower()
        )

    # ---------------------------------
    # OUTLIERS (solo columnas relevantes)
    # ---------------------------------
    outlier_cols = ["costo"]
    for col in outlier_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)

        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        outliers = df[
        (df[col] < lower) |
        (df[col] > upper)
            ]
        print(f"Outliers detectados en {col}: {len(outliers)}")
    return df

##EXAMENES
def clean_examenes(
    examenes: pd.DataFrame
) -> pd.DataFrame:
    """
    Limpieza del dataset de exámenes médicos.

    Procesos realizados:
    - Eliminación de duplicados por ID
    - Conversión de tipos
    - Tratamiento de nulos
    - Normalización de strings
    - Detección de outliers
    """

    # ---------------------------------
    # COPIA DEL DATAFRAME
    # ---------------------------------

    df = examenes.copy()

    # ---------------------------------
    # INFORMACIÓN INICIAL
    # ---------------------------------

    print("Filas originales:", len(df))

    # ---------------------------------
    # DUPLICADOS POR ID
    # ---------------------------------

    duplicados = df.duplicated(
        subset=["id_examen"]
    ).sum()

    print(
        "Duplicados detectados:",
        duplicados
    )

    df = df.drop_duplicates(
        subset=["id_examen"]
    )

    # ---------------------------------
    # CONVERTIR IDS
    # ---------------------------------

    df["id_examen"] = pd.to_numeric(
        df["id_examen"],
        errors="coerce"
    )

    df["id_consulta"] = pd.to_numeric(
        df["id_consulta"],
        errors="coerce"
    )

    # ---------------------------------
    # ELIMINAR IDS PRINCIPALES NULOS
    # ---------------------------------

    df = df.dropna(
        subset=["id_examen"]
    )

    # ---------------------------------
    # FECHAS
    # ---------------------------------

    df["fecha_examen"] = pd.to_datetime(
        df["fecha_examen"],
        errors="coerce"
    )

    # ---------------------------------
    # RESULTADOS NUMÉRICOS
    # ---------------------------------

    df["resultado"] = pd.to_numeric(
        df["resultado"],
        errors="coerce"
    )

    # ---------------------------------
    # RELLENAR NULOS NUMÉRICOS
    # ---------------------------------

    mediana_resultado = df["resultado"].median()

    df["resultado"] = df["resultado"].fillna(
        mediana_resultado
    )

    # ---------------------------------
    # COLUMNAS STRING
    # ---------------------------------

    string_cols = [
        "tipo_examen",
        "valor_referencia",
        "unidad",
        "laboratorio"
    ]

    # ---------------------------------
    # LIMPIEZA DE STRINGS
    # ---------------------------------

    for col in string_cols:

        df[col] = (
            df[col]
            .fillna("sin informacion")
            .astype(str)
            .str.strip()
            .str.lower()
        )

    # ---------------------------------
    # DETECCIÓN DE OUTLIERS
    # ---------------------------------

    Q1 = df["resultado"].quantile(0.25)
    Q3 = df["resultado"].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df["resultado"] < lower) |
        (df["resultado"] > upper)
    ]

    print(
        f"Outliers detectados en resultado: {len(outliers)}"
    )

    # ---------------------------------
    # INFORMACIÓN FINAL
    # ---------------------------------

    print("Filas finales:", len(df))

    return df

##MEDICAMENTOS
def clean_medicamentos(
    medicamentos: pd.DataFrame
) -> pd.DataFrame:
    """
    Limpieza del dataset de medicamentos.

    Procesos realizados:
    - Eliminación de duplicados por ID
    - Conversión de tipos
    - Tratamiento de nulos
    - Normalización de strings
    - Detección de outliers
    """

    # ---------------------------------
    # COPIA DEL DATAFRAME
    # ---------------------------------

    df = medicamentos.copy()

    # ---------------------------------
    # INFORMACIÓN INICIAL
    # ---------------------------------

    print("Filas originales:", len(df))

    # ---------------------------------
    # DUPLICADOS POR ID
    # ---------------------------------

    duplicados = df.duplicated(
        subset=["id_prescripcion"]
    ).sum()

    print(
        "Duplicados detectados:",
        duplicados
    )

    df = df.drop_duplicates(
        subset=["id_prescripcion"]
    )

    # ---------------------------------
    # CONVERTIR IDS
    # ---------------------------------

    df["id_prescripcion"] = pd.to_numeric(
        df["id_prescripcion"],
        errors="coerce"
    )

    df["id_consulta"] = pd.to_numeric(
        df["id_consulta"],
        errors="coerce"
    )

    # ---------------------------------
    # ELIMINAR IDS PRINCIPALES NULOS
    # ---------------------------------

    df = df.dropna(
        subset=["id_prescripcion"]
    )

    # ---------------------------------
    # VARIABLES NUMÉRICAS
    # ---------------------------------

    numeric_cols = [
        "duracion_dias",
        "costo_unitario"
    ]

    for col in numeric_cols:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

        mediana = df[col].median()

        if not pd.isna(mediana):

            df[col] = df[col].fillna(
                mediana
            )

    # ---------------------------------
    # VARIABLES STRING
    # ---------------------------------

    string_cols = [
        "medicamento",
        "dosis",
        "frecuencia"
    ]

    # ---------------------------------
    # LIMPIEZA DE STRINGS
    # ---------------------------------

    for col in string_cols:

        df[col] = (
            df[col]
            .fillna("sin informacion")
            .astype(str)
            .str.strip()
            .str.lower()
        )

    # ---------------------------------
    # DETECCIÓN DE OUTLIERS
    # ---------------------------------

    Q1 = df["costo_unitario"].quantile(0.25)
    Q3 = df["costo_unitario"].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df["costo_unitario"] < lower) |
        (df["costo_unitario"] > upper)
    ]

    print(
        f"Outliers detectados en costo_unitario: {len(outliers)}"
    )

    # ---------------------------------
    # INFORMACIÓN FINAL
    # ---------------------------------

    print("Filas finales:", len(df))

    return df

##PACIENTES
def clean_pacientes(
    pacientes: pd.DataFrame
) -> pd.DataFrame:
    """
    Limpieza del dataset de pacientes.

    Procesos realizados:
    - Eliminación de duplicados por ID
    - Conversión de tipos
    - Tratamiento de nulos
    - Normalización de strings
    - Detección de datos inconsistentes
    """

    # ---------------------------------
    # COPIA DEL DATAFRAME
    # ---------------------------------

    df = pacientes.copy()

    # ---------------------------------
    # INFORMACIÓN INICIAL
    # ---------------------------------

    print("Filas originales:", len(df))

    # ---------------------------------
    # DUPLICADOS POR ID
    # ---------------------------------

    duplicados = df.duplicated(
        subset=["id_paciente"]
    ).sum()

    print(
        "Duplicados detectados:",
        duplicados
    )

    df = df.drop_duplicates(
        subset=["id_paciente"]
    )

    # ---------------------------------
    # CONVERTIR ID
    # ---------------------------------

    df["id_paciente"] = pd.to_numeric(
        df["id_paciente"],
        errors="coerce"
    )

    # ---------------------------------
    # ELIMINAR IDs NULOS
    # ---------------------------------

    df = df.dropna(
        subset=["id_paciente"]
    )

    # ---------------------------------
    # FECHAS
    # ---------------------------------

    df["fecha_nacimiento"] = pd.to_datetime(
        df["fecha_nacimiento"],
        errors="coerce"
    )

    # ---------------------------------
    # TELÉFONOS
    # ---------------------------------

    df["telefono"] = pd.to_numeric(
        df["telefono"],
        errors="coerce"
    )

    # ---------------------------------
    # NULOS NUMÉRICOS
    # ---------------------------------

    mediana_telefono = df["telefono"].median()

    df["telefono"] = df["telefono"].fillna(
        mediana_telefono
    )

    # ---------------------------------
    # COLUMNAS STRING
    # ---------------------------------

    string_cols = [
        "nombre",
        "rut",
        "genero",
        "prevision",
        "comuna"
    ]

    # ---------------------------------
    # LIMPIEZA DE STRINGS
    # ---------------------------------

    for col in string_cols:

        df[col] = (
            df[col]
            .fillna("sin informacion")
            .astype(str)
            .str.strip()
            .str.lower()
        )

    # ---------------------------------
    # DETECCIÓN DE OUTLIERS
    # ---------------------------------

    Q1 = df["telefono"].quantile(0.25)
    Q3 = df["telefono"].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df["telefono"] < lower) |
        (df["telefono"] > upper)
    ]

    print(
        f"Outliers detectados en telefono: {len(outliers)}"
    )

    # ---------------------------------
    # INFORMACIÓN FINAL
    # ---------------------------------

    print("Filas finales:", len(df))

    return df
