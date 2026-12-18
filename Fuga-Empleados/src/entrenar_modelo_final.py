"""Vuelve a entrenar el modelo ganador con los 5.000 empleados.

En la fase 4 la regresión logística L1 se entrenó solo con train (3.500), y en
la fase 5 se evaluó una vez con test (1.500). Para el despliegue se usa toda la
información disponible: se copia el mismo Pipeline (preprocesado e
hiperparámetros) y se entrena de nuevo con los 5.000.

Uso, desde la raíz del proyecto:
    python src/entrenar_modelo_final.py
"""

import joblib
import pandas as pd
from sklearn.base import clone

import config
from preparacion import cargar_datos, preparar


def main():
    X, y = preparar(cargar_datos())
    print(f'Empleados: {len(X)}  |  Tasa de fuga: {y.mean():.1%}')

    # Mismo Pipeline que la fase 4, sin entrenar: clone copia la estructura y los
    # hiperparámetros (C, L1, solver, semilla), pero no lo aprendido.
    modelo_fase4 = joblib.load(config.MODELO_FASE4)
    modelo_final = clone(modelo_fase4)
    modelo_final.fit(X, y)

    # Comparación de coeficientes: comprueba que el modelo no cambia de forma
    nombres = modelo_final['prep'].get_feature_names_out()
    coefs = pd.DataFrame({
        'fase_4': modelo_fase4['clf_log'].coef_[0],
        'final': modelo_final['clf_log'].coef_[0],
    }, index=nombres)
    activas = coefs[(coefs != 0).any(axis=1)].sort_values('final', key=abs, ascending=False)

    print(f"\nVariables activas: {(coefs['fase_4'] != 0).sum()} en la fase 4, "
          f"{(coefs['final'] != 0).sum()} en el modelo final")
    print(activas.round(3).to_string())

    config.MODELO_FINAL.parent.mkdir(exist_ok=True)
    joblib.dump(modelo_final, config.MODELO_FINAL)
    print(f'\nModelo guardado en {config.MODELO_FINAL.relative_to(config.RAIZ)}')


if __name__ == '__main__':
    main()
