"""
This is a boilerplate pipeline 'data_transform'
generated using Kedro 1.3.0
"""
import pandas as pd


def merge_datasets(
    pacientes: pd.DataFrame,
    consultas: pd.DataFrame,
    medicamentos: pd.DataFrame,
    examenes: pd.DataFrame
) -> pd.DataFrame:
    """
    Integra todos los datasets clínicos.
    """

    # ---------------------------------
    # PACIENTES + CONSULTAS
    # ---------------------------------

    df = consultas.merge(
        pacientes,
        on="id_paciente",
        how="left"
    )

    # ---------------------------------
    # MEDICAMENTOS
    # ---------------------------------

    df = df.merge(
        medicamentos,
        on="id_consulta",
        how="left"
    )

    # ---------------------------------
    # EXÁMENES
    # ---------------------------------

    df = df.merge(
        examenes,
        on="id_consulta",
        how="left"
    )

    print("Dataset integrado:", df.shape)

    return df
import pandas as pd

from sklearn.preprocessing import (
    StandardScaler,
    LabelEncoder
)


def transform_dataset(
    dataset_integrado: pd.DataFrame
) -> pd.DataFrame:
    """
    Transformación avanzada del dataset integrado.

    Incluye:
    - Feature engineering
    - Groupby
    - Pivot tables
    - Encoding categórico
    - Escalado numérico
    """

    df = dataset_integrado.copy()

    print("Filas iniciales:", len(df))

    # =================================================
    # FEATURE ENGINEERING
    # =================================================

    # ---------------------------------
    # EDAD
    # ---------------------------------

    if "fecha_nacimiento" in df.columns:

        df["fecha_nacimiento"] = pd.to_datetime(
            df["fecha_nacimiento"],
            errors="coerce"
        )

        df["edad"] = (
            pd.Timestamp.today().year
            - df["fecha_nacimiento"].dt.year
        )

    # ---------------------------------
    # AÑO / MES CONSULTA
    # ---------------------------------

    if "fecha" in df.columns:

        df["fecha"] = pd.to_datetime(
            df["fecha"],
            errors="coerce"
        )

        df["anio_consulta"] = (
            df["fecha"].dt.year
        )

        df["mes_consulta"] = (
            df["fecha"].dt.month
        )

    # ---------------------------------
    # CANTIDAD MEDICAMENTOS
    # ---------------------------------

    if "medicamento" in df.columns:

        medicamentos_por_consulta = (

            df.groupby("id_consulta")[
                "medicamento"
            ]

            .count()

            .reset_index()

            .rename(
                columns={
                    "medicamento":
                    "cantidad_medicamentos"
                }
            )

        )

        df = df.merge(
            medicamentos_por_consulta,
            on="id_consulta",
            how="left"
        )

    # ---------------------------------
    # CANTIDAD EXÁMENES
    # ---------------------------------

    if "tipo_examen" in df.columns:

        examenes_por_consulta = (

            df.groupby("id_consulta")[
                "tipo_examen"
            ]

            .count()

            .reset_index()

            .rename(
                columns={
                    "tipo_examen":
                    "cantidad_examenes"
                }
            )

        )

        df = df.merge(
            examenes_por_consulta,
            on="id_consulta",
            how="left"
        )

    # ---------------------------------
    # COSTO TOTAL
    # ---------------------------------

    if (
        "costo" in df.columns and
        "costo_unitario" in df.columns
    ):

        df["costo_total"] = (
            df["costo"]
            +
            df["costo_unitario"]
        )

    # =================================================
    # GROUPBY ANALYSIS
    # =================================================

    print("\nCosto promedio por especialidad:")

    if (
        "especialidad" in df.columns and
        "costo" in df.columns
    ):

        resumen_especialidad = (

            df.groupby("especialidad")[
                "costo"
            ]

            .mean()

            .sort_values(
                ascending=False
            )

        )

        print(resumen_especialidad)

    # =================================================
    # PIVOT TABLE
    # =================================================

    if (
        "genero" in df.columns and
        "especialidad" in df.columns and
        "costo" in df.columns
    ):

        pivot = pd.pivot_table(

            df,

            values="costo",

            index="genero",

            columns="especialidad",

            aggfunc="mean"

        )

        print("\nPivot table:")
        print(pivot)

    # =================================================
    # ENCODING CATEGÓRICO
    # =================================================

    categorical_cols = df.select_dtypes(
        include=["object"]
    ).columns

    encoder = LabelEncoder()

    for col in categorical_cols:

        try:

            df[col] = encoder.fit_transform(
                df[col].astype(str)
            )

        except:

            pass

    # =================================================
    # ESCALADO NUMÉRICO
    # =================================================

    numeric_cols = df.select_dtypes(
        include=["int64", "float64"]
    ).columns

    scaler = StandardScaler()

    df[numeric_cols] = scaler.fit_transform(
        df[numeric_cols]
    )

    # =================================================
    # REPORTE FINAL
    # =================================================

    print("\nFilas finales:", len(df))
    print("Columnas finales:", len(df.columns))

    return df