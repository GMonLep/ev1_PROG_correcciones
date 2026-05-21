"""
This is a boilerplate pipeline 'data_transform'
generated using Kedro 1.3.0
"""

from kedro.pipeline import Node, Pipeline  

from .nodes import (
    merge_datasets, transform_dataset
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
            Node(
                func=transform_dataset,
                inputs="dataset_integrado",
                outputs="dataset_modelado",
                name="transform_dataset_node"
                ),

        ]

    )