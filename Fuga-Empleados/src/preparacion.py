"""Preparación de los datos: las mismas transformaciones que el notebook 03.

Se reúnen en una función para aplicarlas a cualquier fichero con el formato
original (los 5.000 empleados actuales o una nueva extracción de RRHH) sin
repetir el notebook.
"""

import numpy as np
import pandas as pd

import config

ORDEN_EDUCACION = {'High School': 0, 'Bachelors': 1, 'Masters': 2, 'PhD': 3}
ORDEN_EDAD = {'21-30': 0, '31-40': 1, '41-50': 2, '51+': 3}


def cargar_datos(ruta=config.DATOS_RAW):
    """Lee el CSV original."""
    return pd.read_csv(ruta)


def preparar(df_raw):
    """Devuelve (X, y) con las variables tal como las espera el modelo.

    Si el fichero no trae la columna de fuga (datos nuevos), y es None.
    """
    df = df_raw.copy()

    # Variables nuevas
    df['log_income'] = np.log(df['monthly_income'])
    df['age_bin'] = pd.cut(
        df['age'],
        bins=[20, 30, 40, 50, 65],
        labels=['21-30', '31-40', '41-50', '51+'],
    )

    df = df.set_index('employee_id')

    # Codificación de variables ordinales y binarias
    df['education_level'] = df['education_level'].map(ORDEN_EDUCACION)
    df['age_bin'] = df['age_bin'].astype(str).map(ORDEN_EDAD)
    df['uses_ai_tools_at_work'] = df['uses_ai_tools_at_work'].astype(int)

    # job_role se descartó en la fase 3
    df = df.drop(columns='job_role')

    y = None
    if config.VARIABLE_OBJETIVO in df.columns:
        y = df.pop(config.VARIABLE_OBJETIVO).map({'No': 0, 'Yes': 1})

    return df, y
