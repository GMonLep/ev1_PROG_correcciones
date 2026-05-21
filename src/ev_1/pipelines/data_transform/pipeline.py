"""
This is a boilerplate pipeline 'data_transform'
generated using Kedro 1.3.0
"""

from kedro.pipeline import Node, Pipeline  

from .nodes import (
    merge_datasets
)


def create_pipeline(**kwargs) -> Pipeline:

    return Pipeline(

        [

            # ---------------------------------
            # INTEGRACIÓN DE DATASETS
            # ---------------------------------

            Node(
                func=merge_datasets,

                inputs=[
                    "pacientes_clean",
                    "consultas_clean",
                    "medicamentos_clean",
                    "examenes_clean"
                ],

                outputs="dataset_integrado",

                name="merge_datasets_node"
            ),

        ]

    )