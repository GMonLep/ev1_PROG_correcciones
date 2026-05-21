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