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
│   └── processed/        # Conjuntos train/test tras la preparación
├── docs/
│   └── Metodologia.md    # Desarrollo de la metodología CRISP-DM
├── models/               # Modelos entrenados (pendiente)
├── notebooks/
│   ├── 02_compresion_datos.ipynb        # Fase 2: comprensión de los datos
│   ├── 03_preparacion_datos.ipynb       # Fase 3: preparación de los datos
│   ├── 04_0_modelo_base.ipynb           # Fase 4: modelo base de referencia (Dummy)
│   └── 04_01_regresion_logistica.ipynb  # Fase 4: regresión logística
├── reports/
│   ├── figures/          # Gráficos para los informes
│   └── resultados/       # Métricas y predicciones de cada modelo
├── src/                  # Código reutilizable en Python (pendiente)
├── requirements.txt      # Dependencias del proyecto
└── README.md
```

## Fases del proyecto

| Fase CRISP-DM | Estado | Dónde |
|---|---|---|
| 1. Comprensión del negocio | Completada | [`docs/Metodologia.md`](docs/Metodologia.md) |
| 2. Comprensión de los datos | Completada | [`notebooks/02_compresion_datos.ipynb`](notebooks/02_compresion_datos.ipynb) |
| 3. Preparación de los datos | Completada | [`notebooks/03_preparacion_datos.ipynb`](notebooks/03_preparacion_datos.ipynb), `data/processed/` |
| 4. Modelado | En curso | [`notebooks/04_0_modelo_base.ipynb`](notebooks/04_0_modelo_base.ipynb), [`notebooks/04_01_regresion_logistica.ipynb`](notebooks/04_01_regresion_logistica.ipynb), [`reports/resultados/`](reports/resultados/) |
| 5. Evaluación | Pendiente | `reports/` |
| 6. Despliegue | Pendiente | `app/` y cuadro de mando en Power BI |

## Puesta en marcha

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
jupyter lab
```
