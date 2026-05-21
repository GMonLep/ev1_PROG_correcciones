"""
This is a boilerplate pipeline 'data_validation'
generated using Kedro 1.3.0
"""

from kedro.pipeline import Node, Pipeline  #

from .nodes import (
    validate_dataset, validate_model_dataset
)


def create_pipeline(**kwargs) -> Pipeline:

    return Pipeline(

        [

            Node(
                func=validate_dataset,

                inputs="dataset_integrado",

                outputs="validation_report",

                name="validate_dataset_node"
            ),
            Node(
                func=validate_model_dataset,
                
                inputs="dataset_modelado",
                
                outputs="validation_model_report",
                
                name="validate_model_dataset_node"
)

        ]

    )