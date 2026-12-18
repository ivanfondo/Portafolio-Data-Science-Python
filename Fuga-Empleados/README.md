# Fuga de empleados y cómo abordarlo desde una perspectiva analítica

El problema que se presenta es la rotación indeseada de empleados, sea por desgaste o por otros motivos. Esta rotación indeseada implica, desde la perspectiva de la empresa, la posibilidad de perder empleados clave y con un gran conocimiento, que serán difíciles de sustituir.

La sustitución de estos empleados no solo acarrea los costes de iniciar un nuevo proceso de selección, sino también aquellos costes ocultos asociados a la curva de aprendizaje del nuevo empleado, lo que implicará la ralentización de proyectos.

Para abordar este problema se plantea una solución: construir un algoritmo mediante aprendizaje automático que ayude al departamento de Recursos Humanos a detectar a aquellos empleados que se van a ir, pero no a todos, sino a los que tienen mayor valor para la empresa. No todos los empleados que se van tienen el mismo valor, por tanto, saber diferenciar a los que aportan más es un elemento diferenciador.

## Metodología

Para desarrollar el proyecto se aplica la metodología CRISP-DM, cuyo desarrollo completo se puede seguir en el siguiente enlace: [`docs/Metodologia.md`](docs/Metodologia.md).

## Datos

Los datos se extraen de la web pública **Kaggle** ([Employee Attrition and HR Analytics 2026](https://www.kaggle.com/datasets/uditjain13/employee-attrition-and-hr-analytics-2026)) en formato CSV (`employee_attrition_hr_2026.csv`). Contienen 5.000 empleados y 29 columnas, entre ellas nivel de estudios, salario, experiencia, cargo y fuga. Los datos no se versionan en el repositorio (ver [`.gitignore`](.gitignore)), por lo que hay que descargarlos desde el enlace y guardarlos en `data/raw/`.

## Esquema del proyecto

```
Fuga-Empleados/
├── app/                  # Aplicación / cuadro de mando (pendiente)
├── data/
│   ├── raw/              # Datos originales sin modificar (CSV)
│   ├── processed/        # Conjuntos train/test tras la preparación
│   └── powerbi/          # CSV para el cuadro de mando (generados por src/)
├── docs/
│   └── Metodologia.md    # Desarrollo de la metodología CRISP-DM
├── models/               # logistica_l1.joblib (train) y logistica_l1_final.joblib (5.000)
├── notebooks/
│   ├── 02_compresion_datos.ipynb        # Fase 2: comprensión de los datos
│   ├── 03_preparacion_datos.ipynb       # Fase 3: preparación de los datos
│   ├── 04_0_modelo_base.ipynb           # Fase 4: modelo base de referencia (Dummy)
│   ├── 04_01_regresion_logistica.ipynb  # Fase 4: regresión logística
│   ├── 04_02_random_forest.ipynb        # Fase 4: Random Forest
│   ├── 04_03_xgboost.ipynb              # Fase 4: XGBoost
│   └── 05_evaluacion.ipynb              # Fase 5: evaluación en test, escenarios y costes
├── reports/
│   ├── figures/          # Gráficos para los informes
│   └── resultados/       # Métricas y predicciones de cada modelo
├── src/
│   ├── config.py                  # Rutas, semilla y nombres de los factores
│   ├── preparacion.py             # Transformaciones del notebook 03 como función
│   ├── entrenar_modelo_final.py   # Vuelve a entrenar la logística L1 con los 5.000
│   └── exportar_powerbi.py        # empleados.csv, factores.csv y curva_test.csv
├── requirements.txt      # Dependencias del proyecto
└── README.md
```

## Fases del proyecto

| Fase CRISP-DM | Estado | Dónde |
|---|---|---|
| 1. Comprensión del negocio | Completada | [`docs/Metodologia.md`](docs/Metodologia.md) |
| 2. Comprensión de los datos | Completada | [`notebooks/02_compresion_datos.ipynb`](notebooks/02_compresion_datos.ipynb) |
| 3. Preparación de los datos | Completada | [`notebooks/03_preparacion_datos.ipynb`](notebooks/03_preparacion_datos.ipynb), `data/processed/` |
| 4. Modelado | Completada | [`notebooks/04_0_modelo_base.ipynb`](notebooks/04_0_modelo_base.ipynb), [`notebooks/04_01_regresion_logistica.ipynb`](notebooks/04_01_regresion_logistica.ipynb), [`notebooks/04_02_random_forest.ipynb`](notebooks/04_02_random_forest.ipynb), [`notebooks/04_03_xgboost.ipynb`](notebooks/04_03_xgboost.ipynb), [`reports/resultados/`](reports/resultados/) |
| 5. Evaluación | Completada | [`notebooks/05_evaluacion.ipynb`](notebooks/05_evaluacion.ipynb), [`models/`](models/), [`reports/figures/`](reports/figures/) |
| 6. Despliegue | En curso | [`src/`](src/), `data/powerbi/` y cuadro de mando en Power BI |

## Resultados

### Comparación de modelos (validación cruzada)

Resultados en validación cruzada sobre el conjunto de entrenamiento. El umbral de cada modelo se fija para detectar al menos el 80% de las fugas.

| Modelo | Variables | AUC validación | AUC-PR | Precisión con Recall del 80% |
|---|---|---|---|---|
| Dummy (referencia) | - | 0,500 | 0,179 | - |
| Regresión logística L1 | 16 | 0,768 | 0,426 | 30% |
| Random Forest reducido | 11 | 0,765 | 0,410 | 30% |
| XGBoost reducido | 11 | 0,767 | 0,405 | 30% |

Los tres algoritmos empatan: las diferencias son menores que la variación entre particiones (±0,03), y ninguno alcanza el objetivo de AUC-ROC de 0,80. Que modelos tan distintos lleguen al mismo resultado apunta a que el límite está en la información que aportan los datos. Los tres coinciden en los factores de riesgo principales: el desgaste (`burnout_score`), el bajo compromiso (`engagement_score`) y la falta de apoyo del responsable (`manager_support_score`).

Ante el empate, se elige el modelo más sencillo e interpretable: la **regresión logística L1**.

### Evaluación en test

El modelo elegido se evalúa una sola vez sobre el conjunto test (1.500 empleados, 268 fugas), con el umbral de 0,14 fijado en validación.

| Métrica | Validación (OOF) | Test |
|---|---|---|
| AUC-ROC | 0,766 | 0,807 |
| AUC-PR | 0,426 | 0,483 |
| Recall | 0,801 | 0,836 |
| Precisión | 0,298 | 0,316 |

El modelo generaliza: en test iguala o mejora los resultados de validación. Detecta 224 de las 268 fugas (84%), a cambio de señalar a 709 empleados. Con una eficacia supuesta de las medidas de retención del 30%, la rotación bajaría del 18% al 13,7%, por debajo del objetivo del 14%, y la intervención es rentable en todos los umbrales estudiados. El detalle de los escenarios y del coste-beneficio está en la [metodología](docs/Metodologia.md).

La siguiente fase es el despliegue: un cuadro de mando en Power BI en el que RRHH podrá ajustar el umbral y los supuestos de costes.

## Puesta en marcha

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
jupyter lab
```

Para generar los datos del cuadro de mando (requiere haber ejecutado los notebooks 03 y 04_01):

```bash
python src/entrenar_modelo_final.py   # modelo final con los 5.000 empleados
python src/exportar_powerbi.py        # CSV en data/powerbi/
```
