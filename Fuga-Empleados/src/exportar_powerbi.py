"""Exporta los tres CSV que lee el cuadro de mando de Power BI.

- empleados.csv: una fila por empleado, con su probabilidad de fuga (modelo
  final, entrenado con los 5.000) y las columnas para calcular el coste de
  sustitución.
- factores.csv: los factores que más pesan en el riesgo de cada empleado.
- curva_test.csv: Recall y precisión para cada umbral, medidos en test con el
  modelo de la fase 4. Es la única medida honesta de cómo funciona cada umbral,
  porque el modelo final ya ha visto a todos los empleados.

Power BI no calcula probabilidades: solo decide, con el umbral, quién salta.

Uso, desde la raíz del proyecto (después de entrenar_modelo_final.py):
    python src/exportar_powerbi.py
"""

import joblib
import numpy as np
import pandas as pd

import config
from preparacion import cargar_datos, preparar


def exportar_empleados(modelo, X):
    """Probabilidad de fuga de cada empleado y columnas para los costes."""
    empleados = X[config.COLUMNAS_POWERBI].copy()
    empleados.insert(0, 'probabilidad', modelo.predict_proba(X)[:, 1].round(4))
    empleados.index.name = 'id'
    return empleados.reset_index()


def variable_original(nombre_columna, columnas_categoricas):
    """Pasa el nombre tras el preprocesado a la variable original.

    'num__burnout_score' -> 'burnout_score'
    'cat__department_Sales' -> 'department'
    """
    tipo, nombre = nombre_columna.split('__', 1)
    if tipo == 'cat':
        for variable in columnas_categoricas:
            if nombre.startswith(variable + '_'):
                return variable
    return nombre


def exportar_factores(modelo, X):
    """Factores principales de cada empleado.

    En una regresión logística, el aporte de cada variable al riesgo es
    coeficiente × valor (ya escalado). Un aporte positivo sube el riesgo
    respecto al empleado medio y uno negativo lo baja. Las columnas de una
    misma variable categórica se suman en un único factor.
    """
    prep, clf = modelo['prep'], modelo['clf_log']

    X_trans = prep.transform(X)
    if hasattr(X_trans, 'toarray'):   # el OneHotEncoder puede devolver matriz dispersa
        X_trans = X_trans.toarray()

    nombres = prep.get_feature_names_out()
    columnas_categoricas = prep.named_transformers_['cat'].feature_names_in_
    aportes = pd.DataFrame(X_trans * clf.coef_[0], index=X.index, columns=nombres)

    # Agrupa por variable original y quita las que el modelo no usa (coeficiente 0)
    grupos = [variable_original(c, columnas_categoricas) for c in nombres]
    aportes = aportes.T.groupby(grupos).sum().T
    aportes = aportes.loc[:, (aportes != 0).any()]

    # Formato largo: una fila por empleado y factor; se quedan los N mayores en valor absoluto
    largo = aportes.stack().rename('efecto').reset_index()
    largo.columns = ['id', 'variable', 'efecto']
    largo['orden'] = largo['efecto'].abs()
    largo = (largo.sort_values(['id', 'orden'], ascending=[True, False])
                  .groupby('id').head(config.N_FACTORES))

    largo['factor'] = largo['variable'].map(config.NOMBRES_FACTORES).fillna(largo['variable'])
    largo['efecto'] = largo['efecto'].round(4)
    return largo[['id', 'factor', 'efecto']].reset_index(drop=True)


def exportar_curva_test():
    """Recall y precisión en test para una rejilla de umbrales."""
    X_test = pd.read_csv(config.DATOS_PROCESADOS / 'X_test.csv', index_col='employee_id')
    y_test = pd.read_csv(config.DATOS_PROCESADOS / 'y_test.csv',
                         index_col='employee_id').squeeze('columns')

    modelo_fase4 = joblib.load(config.MODELO_FASE4)
    prob = modelo_fase4.predict_proba(X_test)[:, 1]
    reales = y_test.values == 1

    filas = []
    for u in np.arange(config.PASO_CURVA, 1, config.PASO_CURVA):
        senalados = prob >= u
        detectadas = (senalados & reales).sum()
        filas.append({
            'umbral': round(u, 3),
            'recall': round(detectadas / reales.sum(), 4),
            # Sin señalados la precisión no existe; se deja vacía
            'precision': round(detectadas / senalados.sum(), 4) if senalados.any() else np.nan,
        })
    return pd.DataFrame(filas)


def main():
    X, _ = preparar(cargar_datos())
    modelo_final = joblib.load(config.MODELO_FINAL)

    config.CARPETA_POWERBI.mkdir(parents=True, exist_ok=True)

    tablas = {
        'empleados.csv': exportar_empleados(modelo_final, X),
        'factores.csv': exportar_factores(modelo_final, X),
        'curva_test.csv': exportar_curva_test(),
    }
    for nombre, tabla in tablas.items():
        # utf-8-sig: Power BI y Excel reconocen solos los acentos. Decimales con punto:
        # al importar en Power BI, indicar configuración regional inglesa si hace falta.
        tabla.to_csv(config.CARPETA_POWERBI / nombre, index=False, encoding='utf-8-sig')
        print(f'{nombre:<15} {len(tabla):>6} filas')

    print(f'\nCSV guardados en {config.CARPETA_POWERBI.relative_to(config.RAIZ)}')


if __name__ == '__main__':
    main()
