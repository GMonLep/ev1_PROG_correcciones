"""
This is a boilerplate pipeline 'data_cleaning'
generated using Kedro 1.3.0
"""

from kedro.pipeline import Node, Pipeline  

from .nodes import (
    clean_consultas,
    clean_examenes,
    clean_medicamentos,
    clean_pacientes
)


def create_pipeline(**kwargs) -> Pipeline:

    return Pipeline(

        [

            # ---------------------------------
            # LIMPIEZA CONSULTAS
            # ---------------------------------

            Node(
                func=clean_consultas,
                inputs="consultas",
                outputs="consultas_clean",
                name="clean_consultas_node"
            ),

            # ---------------------------------
            # LIMPIEZA EXÁMENES
            # ---------------------------------

            Node(
                func=clean_examenes,
                inputs="examenes",
                outputs="examenes_clean",
                name="clean_examenes_node"
            ),

            # ---------------------------------
            # LIMPIEZA MEDICAMENTOS
            # ---------------------------------

            Node(
                func=clean_medicamentos,
                inputs="medicamentos",
                outputs="medicamentos_clean",
                name="clean_medicamentos_node"
            ),

            # ---------------------------------
            # LIMPIEZA PACIENTES
            # ---------------------------------

            Node(
                func=clean_pacientes,
                inputs="pacientes",
                outputs="pacientes_clean",
                name="clean_pacientes_node"
            ),

        ]

    )