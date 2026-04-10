"""
This is a boilerplate pipeline 'data_cleaning'
generated using Kedro 1.3.0
"""
import pandas as pd
import numpy as np


def clean_consultas(consultas: pd.DataFrame) -> pd.DataFrame:
    df = consultas.copy()
    df = df.drop_duplicates()

    # str -> int para costo
    df["costo"] = pd.to_numeric(df["costo"], errors="coerce")
    
    #formato de fecha
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")

    #valores no conocidos 
    
    #separamos columnas numéricas con las de otros formatos
    
    numeric_cols = df.select_dtypes(include=np.number).columns
    otros_cols = df.select_dtypes(include=["object", "string"]).columns
    
    # Para valores númericos los nulos se rellenaran con la mediana
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    # Para datos no númericos o con un formato más complejo, simplemente "Sin información"
    for col in otros_cols:
        df[col] = df[col].fillna("Sin información")

    #strings normalizadoss
    for col in df.select_dtypes(include="object").columns:
        df[col] = (
            df[col]
            .str.strip()
            .str.lower()
        )

    for col in numeric_cols:

        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)

        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        df = df[(df[col] >= lower) & (df[col] <= upper)]
        
    df
    return df