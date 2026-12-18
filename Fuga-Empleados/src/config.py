"""Configuración común del despliegue: rutas, semilla y nombres de las variables.

Todos los scripts de src/ importan este módulo, así las rutas y los valores
fijos se cambian en un solo sitio.
"""

from pathlib import Path

# --- Rutas -------------------------------------------------------------------
# Raíz del proyecto (la carpeta que contiene src/), sin depender de desde dónde
# se lance el script.
RAIZ = Path(__file__).resolve().parents[1]

DATOS_RAW = RAIZ / 'data' / 'raw' / 'employee_attrition_hr_2026.csv'
DATOS_PROCESADOS = RAIZ / 'data' / 'processed'
CARPETA_POWERBI = RAIZ / 'data' / 'powerbi'   # CSV que lee Power BI (no se versionan)

MODELO_FASE4 = RAIZ / 'models' / 'logistica_l1.joblib'         # entrenado solo con train
MODELO_FINAL = RAIZ / 'models' / 'logistica_l1_final.joblib'   # entrenado con los 5.000

COMPARATIVA = RAIZ / 'reports' / 'resultados' / 'comparativa_modelos.csv'
NOMBRE_MODELO = 'Logística L1'   # fila de la comparativa con el umbral fijado en la fase 4

# --- Valores fijos -----------------------------------------------------------
SEED = 42
VARIABLE_OBJETIVO = 'attrition'

# Columnas de empleados.csv que usa Power BI, además de la probabilidad
COLUMNAS_POWERBI = ['department', 'job_level', 'years_at_company', 'monthly_income']

# Número de factores principales que se guardan por empleado
N_FACTORES = 4

# Paso de la curva del test: un umbral cada 0,005, de 0,005 a 0,995
PASO_CURVA = 0.005

# --- Nombres legibles para RRHH ---------------------------------------------
# Los factores se agrupan por variable original (por ejemplo, todas las
# columnas de department suman como un único factor "Departamento").
NOMBRES_FACTORES = {
    'education_level': 'Nivel de estudios',
    'job_level': 'Nivel del puesto',
    'stock_option_level': 'Opciones sobre acciones',
    'salary_hike_pct': 'Subida salarial',
    'years_at_company': 'Antigüedad en la empresa',
    'total_working_years': 'Años de experiencia',
    'years_since_promotion': 'Años desde el último ascenso',
    'num_prior_companies': 'Empresas anteriores',
    'commute_minutes': 'Tiempo de desplazamiento',
    'overtime_hours_per_week': 'Horas extra semanales',
    'business_travel_days_per_year': 'Días de viaje al año',
    'training_hours': 'Horas de formación',
    'manager_support_score': 'Apoyo del responsable',
    'burnout_score': 'Desgaste (burnout)',
    'engagement_score': 'Compromiso',
    'work_life_balance_score': 'Conciliación',
    'performance_rating': 'Valoración del desempeño',
    'last_review_score': 'Nota de la última revisión',
    'uses_ai_tools_at_work': 'Uso de herramientas de IA',
    'perceived_ai_job_risk': 'Riesgo percibido por la IA',
    'log_income': 'Salario',
    'age_bin': 'Edad',
    'gender': 'Género',
    'marital_status': 'Estado civil',
    'department': 'Departamento',
    'work_mode': 'Modalidad de trabajo',
}
