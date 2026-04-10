# DATASET 4: Hospital Management Dataset
https://www.kaggle.com/datasets/kanakbaghel/hospital-management-dataset

## REPORTE DE CAMBIOS

### data_ingestion

Cambio: se añade diagnostic_report.csv al catalog en 02_intermediate para que el pipeline efectivamente guarde el reporte en un csv. 
![alt text](evidencias/image.png)

Resultado
![alt text](evidencias/image-1.png)

### data_ingestion
Cambio: se arregla error -> TypeError: Cannot perform reduction 'median' with string dtype
Se estaba condicionando de forma incorrecta, lo que resultaba en que datos de tipo str se fueran al else. Por ahora se reemplazaran los nulls númericos con la media.
![alt text](evidencias/image-2.png)
Resultado: separamos los tipos de datos y los manejamos individualmente
![alt text](evidencias/image-3.png)