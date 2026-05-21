"""
This is a boilerplate pipeline 'data_ingestion'
generated using Kedro 1.3.0
"""

from kedro.pipeline import Node, Pipeline  
from .nodes import generar_diagnostico_inicial


def create_pipeline(**kwargs):

    return Pipeline([
        Node(
            func=generar_diagnostico_inicial,
            inputs=[
                "pacientes",
                "consultas",
                "medicamentos",
                "examenes"
            ],
            outputs="reporte_ingestion",
            name="generar_reporte_ingestion_node"
        )
    ])