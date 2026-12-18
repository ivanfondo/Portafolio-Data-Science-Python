## Metodología CRISP-DM

### 1. Comprensión del negocio
#### 1.1 Determinar los objetivos de negocio

**Contexto**

Actualmente la empresa no tiene forma de detectar y anticiparse a la fuga de empleados y directivos. Este problema implica la posible pérdida de personas con gran talento y conocimiento de los procesos internos. Sustituirlas supone un coste de formación y aprendizaje para el candidato que ocupe el puesto, un periodo que ralentiza los proyectos ya en marcha.

Ante este problema surge la oportunidad de crear un sistema que ayude al equipo de RRHH a detectar con antelación a los empleados más propensos a dejar la empresa. Con ese conocimiento, RRHH puede estudiar cada posible fuga y determinar si dejar que se vaya supone un coste adicional o si la persona tiene fácil reposición. Así, cuando se quiera evitar la salida, se puede desarrollar un paquete de medidas para intentar revertir la situación.

**Objetivos de negocio**

Tal como se indica, el objetivo empresarial consiste en reducir la rotación de aquellos empleados que compensa retener y los costes ocultos asociados a la rotación no deseada, como el ya mencionado aprendizaje del nuevo candidato y los costes de entrevistar y buscar a un sustituto.

**Criterios de éxito del negocio**

Desde el punto de vista empresarial, el éxito se alcanza si se logra reducir la tasa de rotación actual, del 18% al 14%, en un periodo de 12 meses, es decir, con la revisión anual. Para ello, se obtendrán las probabilidades de riesgo de fuga 3 meses antes de la revisión, lo que permite al equipo de RRHH estudiar al empleado para ver si merece la pena retenerlo. La reducción se buscará solo entre los perfiles que compensa retener.

Actualmente, la tasa de rotación solo se puede medir a posteriori, tras la fuga del empleado. Además, para realizar el estudio, se establecerán unos costes de sustitución por tipo de puesto y experiencia del empleado, que ayudarán a RRHH a determinar si compensa evitar la rotación. Estos costes son estimaciones realizadas por el departamento de RRHH que sirven como referencia.
 
#### 1.2 Evaluar la situación

**Inventario de recursos**

Para el desarrollo de este problema contamos con los datos cedidos de la empresa sobre sus empleados, en los que se recoge nivel de estudios, salarios, experiencia, cargo, fuga, etc. Esta información se encuentra disponible en un archivo CSV.

El software disponible para el tratamiento y modelado es Python. Posteriormente se creará un cuadro de mando en Power BI para la gestión.

Finalmente, la fuente de información más directa, después de los datos, será el canal de comunicación con RRHH, que son los promotores del proyecto y quienes darán el uso final.

**Requisitos, supuestos y restricciones**

Entre los requisitos está un modelo que devuelva las probabilidades de fuga, no simplemente un resultado de Sí/No. Con las probabilidades, RRHH puede priorizar unos empleados sobre otros. Además, el modelo debe proporcionar información sobre qué variables tienen más peso para determinar esta probabilidad, de modo que RRHH pueda plantear una solución a medida para ese empleado o grupo de empleados.

Al establecer diferentes supuestos sobre los costes de cada grupo de empleados, será posible tener un baremo de control más tangible. Se asume además que el patrón histórico de fugas se mantendrá en el futuro, que los datos reflejan el comportamiento real de los empleados, que las variables estarán disponibles 3 meses antes de la revisión y que RRHH actuará sobre las predicciones del modelo.

Finalmente, hay que tener en cuenta varias restricciones, como la normativa sobre protección de datos. Por otra parte, solo se cuenta con los datos del CSV, sin información externa, y al no haber una intervención real, el objetivo del 14% solo podrá estimarse, no comprobarse.

**Riesgos y planes de contingencia**

Dada la complejidad del problema, al tratar de anticiparse a las decisiones de cada individuo, el principal hándicap está en que la solución final sea capaz de calcular bien las probabilidades de fuga. Un mal ajuste o un comportamiento impredecible de un empleado puede provocar costes no esperados. Por un lado, un falso negativo, es decir, no detectar a una persona de alto valor que se va. Por otro, un falso positivo, es decir, obtener una mala detección y ofrecer, por ejemplo, una subida salarial a un empleado que, a pesar de lo que diga el modelo, no tenía en mente irse.

Ante esta situación hay que hacer ajustes en el modelo, probando otras técnicas o variables y fijando el umbral de decisión en función del coste de cada tipo de error. Además, RRHH revisará cada caso antes de actuar, de modo que el modelo sirva de apoyo a la decisión y no la sustituya.

Existen otros riesgos. El desequilibrio entre los empleados que se van (18%) y los que se quedan puede llevar al modelo a ignorar las fugas, por lo que se tendrá en cuenta en el modelado. El uso de variables que no estarían disponibles 3 meses antes de la revisión daría resultados poco realistas, por lo que se revisará su disponibilidad. Por último, con el tiempo el modelo puede perder vigencia, por lo que será necesario reentrenarlo periódicamente.

**Terminología**

*Términos de negocio*

- **Fuga**: salida de un empleado de la empresa. Es el suceso que se quiere anticipar y en los datos aparece como una columna Sí/No.
- **Rotación**: movimiento de salidas de empleados a lo largo de un periodo.
- **Tasa de rotación**: porcentaje de empleados que se van en un periodo. Actualmente es del 18%.
- **Coste de sustitución**: coste de reemplazar a un empleado, que incluye la búsqueda y las entrevistas, la formación y el tiempo de aprendizaje del nuevo candidato. Se estima por tipo de puesto y experiencia.
- **Perfil que compensa retener**: empleado cuyo coste de sustitución justifica aplicar medidas para evitar su salida, frente a los de fácil reposición.
- **Medidas de retención**: acciones que aplica RRHH para evitar la salida de un empleado, como una subida salarial.

*Términos de minería de datos*

- **Variable objetivo**: la variable que se quiere predecir. En este proyecto es la fuga (Sí/No).
- **Probabilidad de fuga**: valor que el modelo asigna a cada empleado y que indica lo probable que es que se vaya. Permite a RRHH priorizar.
- **Falso negativo**: caso en el que el modelo no detecta a un empleado que sí se va.
- **Falso positivo**: caso en el que el modelo señala como posible fuga a un empleado que no pensaba irse.
- **Umbral de decisión**: probabilidad a partir de la cual se considera que un empleado tiene riesgo alto y RRHH estudia su caso.
- **Importancia de las variables**: medida de cuánto pesa cada variable en la predicción del modelo. Permite explicar por qué se señala a un empleado.

**Costes y beneficios**

Los costes que se pueden encontrar son principalmente las medidas de retención que aplique RRHH, incluidas las que se apliquen por error a empleados que no pensaban irse, y el coste del propio proyecto y de su mantenimiento. Para no tener una medida fija se crearán rangos de actuación, lo que permite mayor flexibilidad.

Entre los beneficios tenemos una métrica que es fugas evitadas de cada grupo × coste de sustitución. El beneficio neto resulta de restar a este valor el coste de las medidas de retención, y una medida solo compensa si cuesta menos que sustituir al empleado.

#### 1.3 Determinar objetivos de minería de datos

**Objetivos de minería de datos**

El problema planteado es de clasificación binaria: para cada empleado hay que predecir si se va o se queda. Tal como se ha indicado, no se busca obtener un resultado de Sí/No, sino una probabilidad de fuga, que va de 0 a 100%. Esta probabilidad se calculará 3 meses antes de la revisión anual y servirá para ordenar a los empleados por riesgo.

**Criterios de éxito técnicos**

No se utilizará *Accuracy* como métrica, ya que solo el 18% de los empleados se va y un modelo que dijese que nadie se va acertaría el 82% de las veces sin detectar ninguna fuga.

La primera métrica es el AUC de la curva ROC, que mide lo bien que el modelo separa a los empleados que se van de los que se quedan. De forma no técnica, es la probabilidad de que, al escoger al azar un empleado que se va y otro que se queda, el modelo asigne más riesgo al que se va. Un valor de 0,5 equivale al azar y un valor de 1 a una separación perfecta. Se fija como objetivo un AUC mínimo de 0,80.

Otra métrica importante es el *Recall*, que indica qué proporción de los empleados que se van detecta el modelo. Es importante porque el objetivo es saber cuándo se va alguien, ya que no detectarlo (falso negativo) es lo más caro.

Sin embargo, el Recall no puede mirarse solo, ya que se podría detectar a todos los que se van señalando a todos los empleados. Por eso se acompaña de la *Precisión*, que indica cuántos de los empleados señalados se iban a ir realmente. Una precisión baja supone aplicar medidas de retención a empleados que no pensaban irse (falsos positivos), con el coste que eso implica.

Ambas métricas se mueven en sentido contrario según el umbral de decisión: cuanto más bajo se fija, más empleados se señalan, de modo que sube el Recall pero baja la Precisión. La curva *Precision-Recall* representa este intercambio para todos los umbrales posibles, y con ella se elegirá el umbral que alcance un Recall de al menos 80% con una precisión que RRHH pueda asumir. Como referencia, un modelo sin capacidad predictiva tendría una precisión igual a la tasa de fuga (18%), y el modelo debe superarla con claridad. De forma complementaria se utilizará el área bajo esta curva, más informativa que el AUC-ROC cuando las clases están desequilibradas.

Todas las métricas se calcularán sobre datos que el modelo no ha visto durante el entrenamiento.

#### 1.4 Elaborar plan de proyecto

**Plan de proyecto**

| Fase | Tareas concretas | Entregable |
|---|---|---|
| 2. Comprensión de los datos | Carga del CSV, descripción, exploración, calidad, comprobar las columnas de cargo y experiencia | Informe de exploración |
| 3. Preparación de los datos | Limpieza, nuevas variables, codificación, partición en entrenamiento y test | Dataset final y registro de decisiones |
| 4. Modelado | Modelo base, algoritmos candidatos, ajuste de hiperparámetros, calibración de probabilidades | Modelos comparados |
| 5. Evaluación | Métricas frente a los criterios (AUC ≥ 0,80 y Recall ≥ 80%), curva Precision-Recall, escenarios de umbral, coste-beneficio | Modelo elegido y escenarios |
| 6. Despliegue | Cuadro de mando en Power BI, informe final, revisión del proyecto | Dashboard e informe final |

**Evaluación inicial de herramientas y técnicas**

Para este proyecto, los algoritmos iniciales planteados son:
- Regresión logística
- Random Forest
- XGBoost
- LightGBM

### 2. Comprensión de los datos
#### 2.1 Recopilar datos iniciales

**Informe de recopilación**

Los datos son extraídos de la base de datos de la empresa, mediante archivos CSV. Estos serán almacenados en un repositorio de GitHub para que todos aquellos involucrados en el proyecto tengan acceso a los mismos en todo momento.

**Problemas encontrados y soluciones**

Al tratarse de datos de carácter personal, todos aquellos que se involucren en el proyecto deben firmar un acuerdo de confidencialidad.

#### 2.2 Describir los datos

**Informe de descripción**

Contamos con 29 columnas y 5000 filas. De esas 29 columnas una es la variable objetivo, que vamos a apartar del análisis exploratorio para no ejercer influencia sobre el mismo.

| Nombre Variable | Tipo Variable | Descripción |
|---|---|---|
|employee_id| INT | Identificador del empleado |
|age| INT | Edad del empleado |
|gender| STR | Género del empleado (Male, Female, Non-binary, Prefer not to say) |
|marital_status| STR | Estado civil del empleado (Single, Married, Divorced) |
|education_level| STR | Nivel de estudios del empleado (High School, Bachelors, Masters, PhD) |
|department| STR | Departamento al que pertenece el empleado |
|job_role| STR | Cargo que ocupa el empleado |
|job_level| INT | Nivel jerárquico del puesto, de 1 a 5 |
|monthly_income| INT | Salario mensual del empleado |
|stock_option_level| INT | Nivel de opciones sobre acciones, de 0 a 3 |
|salary_hike_pct| FLOAT | Porcentaje de la última subida salarial |
|years_at_company| FLOAT | Años de antigüedad en la empresa |
|total_working_years| FLOAT | Años totales de experiencia laboral |
|years_since_promotion| FLOAT | Años transcurridos desde el último ascenso |
|num_prior_companies| INT | Número de empresas en las que ha trabajado anteriormente |
|work_mode| STR | Modalidad de trabajo (Onsite, Hybrid, Remote) |
|commute_minutes| INT | Minutos de desplazamiento al lugar de trabajo |
|overtime_hours_per_week| FLOAT | Horas extra semanales |
|business_travel_days_per_year| INT | Días de viaje de trabajo al año |
|training_hours| INT | Horas de formación recibidas |
|manager_support_score| FLOAT | Valoración del apoyo del responsable, de 1 a 10 |
|burnout_score| FLOAT | Nivel de agotamiento laboral, de 1 a 10 |
|engagement_score| FLOAT | Nivel de compromiso con la empresa, de 1 a 10 |
|work_life_balance_score| FLOAT | Valoración de la conciliación entre vida laboral y personal, de 1 a 10 |
|performance_rating| INT | Calificación de desempeño, de 2 a 5 |
|last_review_score| FLOAT | Puntuación de la última evaluación, de 2,8 a 10 |
|uses_ai_tools_at_work| BOOL | Indica si el empleado utiliza herramientas de IA en su trabajo |
|perceived_ai_job_risk| FLOAT | Riesgo percibido de que la IA ponga en peligro su puesto, de 1 a 10 |
|attrition| STR | Variable objetivo: indica si el empleado se ha ido de la empresa (Yes/No) |


**Tipo de variables**

- String: 7 (6 predictoras y la variable objetivo)
- Int: 10
- Float: 11
- Booleana: 1

**Adecuación**

El volumen de datos para el desarrollo del proyecto es más que suficiente, con 5000 empleados hay margen de actuación.

#### 2.3 Explorar los datos

**Informe de exploración**

El análisis exploratorio se guía por 4 preguntas. La variable objetivo, `attrition`, que representa el 18%, se mantiene al margen del análisis.

- **¿Cómo se distribuyen las variables categóricas y numéricas?**

La variable `age` es simétrica, tanto media como mediana son prácticamente idénticas. Por otro lado, `monthly_income`, `overtime_hours_per_week` y `business_travel_days_per_year` tienen la media por encima de la mediana, es decir, cola larga hacia la derecha (asimetría positiva). Para corregir la distribución de salarios se aplica un logaritmo y se pasa de una asimetría de 0,83 a -0,14.

![Distribución del salario mensual y de su logaritmo](../reports/figures/salario_log.png)

- **¿Cómo se comportan los salarios por edad y profesión?**

Los salarios suben con la edad, pero el principal factor que hace subir los salarios es el aumento de `job_level`. Dentro de un mismo nivel, el salario apenas se ve influido por el aumento de la edad. La excepción es el nivel 5 en el tramo de 21 a 30 años, con un salario mediano superior al de sus compañeros de más edad, un caso atípico.

![Salario mediano por tramo de edad y nivel de puesto](../reports/figures/salario_edad_nivel.png)

Tanto ingeniería como I+D son los departamentos mejor pagados, siendo el puesto de manager el que lidera el ranking si se observa por rol.

- **¿Cómo se distribuyen los empleados que usan IA?**

Alrededor del 57% de la plantilla usa IA para realizar el trabajo. La principal diferencia se aprecia si se desglosa este dato por departamento, en donde los mejores pagados, ingeniería e I+D, son los principales consumidores de IA. Por nivel, edad, estudios o modalidad de trabajo el uso es prácticamente plano.

- **¿Qué correlaciones hay entre las variables?**

Pares fuertes: monthly_income–job_level (0,79), total_working_years–years_at_company (0,78), years_at_company–job_level (0,71) y total_working_years–age (0,69).

Hay también pares psicosociales, como engagement_score–manager_support_score (0,62) y work_life_balance_score–overtime_hours_per_week (-0,57).

La multicolinealidad entre antigüedad, experiencia, edad, nivel y salario afecta sobre todo a la regresión logística y se tendrá en cuenta en la fase 4, cuando se trabaje directamente el modelado.

![Correlación de Spearman entre variables numéricas](../reports/figures/correlaciones.png)

#### 2.4 Verificar la calidad de los datos

**Informe de calidad**

El dataset no cuenta con valores duplicados ni con valores nulos. La variable objetivo está desequilibrada, esto será un factor a tener en cuenta a la hora de modelar.

### 3. Preparación de los datos
#### 3.1 Seleccionar datos

**Justificación de inclusión y exclusión**

En esta fase solo se ha eliminado del dataset la variable `job_role`. El principal motivo es la redundancia de información que proporciona la variable `department`. Una es la extensión de la otra, por tanto, se opta por conservar el departamento y descartar el puesto desempeñado.

#### 3.2 Limpiar datos

**Informe de limpieza**

Como ya se ha mencionado en la fase 2, el dataset no contiene duplicados ni valores nulos, por tanto no es necesario hacer una tarea de limpieza.

#### 3.3 Construir nuevos datos

**Atributos derivados**

Se han creado dos variables nuevas a partir de las ya existentes. La primera es `log_income`, que consiste en aplicar el logaritmo a los salarios para corregir el sesgo presente. La segunda es `age_bin`, en donde se crean contenedores de edad para agrupar a los empleados en cuatro tramos: 21-30, 31-40, 41-50 y 51 o más.

Las variables originales se mantienen para utilizarlas directamente en modelos de árboles. En la fase 4 se seleccionan las variables adaptadas a cada algoritmo.

#### 3.4 Integrar datos

En este apartado no se ha realizado nada.

#### 3.5 Formatear los datos

**Cambios sintácticos**

Los cambios aplicados han sido la codificación de algunas variables:
- `attrition`: se mapea para dar formato binario (0/1).
- `uses_ai_tools_at_work`: se modifica el formato de booleano a binario (0/1).
- `education_level`: se aplica un mapeo ordinal de menor a mayor nivel de estudios.
- `age_bin`: se aplica un mapeo ordinal a los contenedores de menor a mayor rango de edad.

El resto de variables que necesitan codificación como `gender`, `marital_status`, `department` y `work_mode` serán codificadas en la fase 4, según las necesidades del modelo. Además, `employee_id` se mueve al índice del dataset para poder identificar a cada empleado posteriormente.

**Conjunto final**

Por último se separa el dataset en conjuntos de entrenamiento (*train*) y prueba (*test*) para la fase de modelado. La separación es 70/30 y estratificada por `attrition`, para mantener la misma proporción de fugas en ambos conjuntos dado el desequilibrio de la variable objetivo. Se fija la semilla (`random_state=42`) para que sea reproducible y los conjuntos se guardan en `data/processed/`.

### 4. Modelado

#### 4.1 Seleccionar la técnica de modelado

**Técnicas candidatas**

Las técnicas seleccionadas para el desarrollo del problema son:
- Dummy Classifier (Modelo base referencia).
- Regresión Logística.
- Random Forest.
- XGBoost.

Cada modelo se construye en un notebook diferente y se guardan los resultados de las métricas para comparar.

**Supuestos de cada técnica**

Cada una de las técnicas requiere un tratamiento de datos diferente, en el caso del modelo `Dummy` no se aplica ningún tratamiento ya que se fija en la variable objetivo y asigna a todos los empleados la misma probabilidad.

Con la `regresión logística` hay que escalar y codificar los datos de forma previa para que el modelo pueda trabajar. Las variables numéricas se escalan para que tengan media 0 y desviación 1, algo necesario al aplicar regularización, ya que la penalización depende de la escala de cada variable. En cuanto a las variables categóricas, se les aplica una transformación dummy u OneHotEncoding que asigna valores 0 y 1 para identificar cada categoría. Además, este modelo asume que la relación de cada variable con el riesgo de fuga es lineal (en escala logit) y es sensible a la multicolinealidad.

Para trabajar con `Random Forest` y `XGBoost` necesitamos codificar las variables categóricas, ya que, al igual que la regresión logística, necesitan que los campos sean numéricos. En cuanto a las variables numéricas, no es necesario escalar los datos, ya que estos algoritmos dividen a los empleados mediante reglas basadas en umbrales y la escala no es relevante. Por el mismo motivo se usan `age` y `monthly_income` originales en lugar de `age_bin` y `log_income`. La multicolinealidad no afecta a sus predicciones, aunque reparte la importancia entre las variables correlacionadas. La principal diferencia a destacar es que se trata de modelos no lineales, por tanto son capaces de capturar relaciones no lineales e interacciones entre variables que la regresión logística no puede.

La diferencia entre ambos está en cómo combinan los árboles. `Random Forest` construye muchos árboles independientes y promedia sus predicciones, mientras que `XGBoost` los construye de forma secuencial, de modo que cada árbol nuevo corrige los errores de los anteriores. Por este motivo, `XGBoost` necesita ajustar la tasa de aprendizaje (`learning_rate`) y puede sobreajustar con más facilidad si no se controla el crecimiento de los árboles.

#### 4.2 Diseñar las pruebas

**Diseño de la validación**

Los modelos se comparan mediante validación cruzada estratificada de 5 particiones (folds) sobre el conjunto de entrenamiento, usando siempre las mismas particiones. De esta forma, cada empleado recibe una probabilidad calculada por un modelo que no ha visto a ese empleado durante su entrenamiento (predicciones *out-of-fold*, OOF).

**Métrica y modelo base**

La métrica principal para medir los resultados es **AUC-ROC** de validación, con la que se comparan los modelos. Observar también el resultado de entrenamiento permite saber si hay sobreajuste o infraajuste. Como referencia se utiliza el modelo `Dummy`, que marca el mínimo a superar.

El umbral de decisión sigue el mismo criterio en todos los modelos, el más alto que alcance un Recall de al menos el 80%. De esta forma, a igual valor de Recall, es mejor el que tenga mayor Precisión.

- El *Recall* es una métrica que nos indica qué proporción de los casos positivos reales logra detectar el modelo.
- La *Precisión* nos indica qué proporción de las predicciones positivas son realmente positivas.

Finalmente, el conjunto test no interviene en el ajuste ni en la comparación de modelos. Se reserva para la evaluación del modelo ganador en la fase 5.

#### 4.3 Construir el modelo

**Configuración de parámetros**

***Dummy Classifier***

Se configura con `strategy='prior'`, que asigna a todos los empleados la tasa de fuga del conjunto de entrenamiento. No cuenta con hiperparámetros que ajustar.

***Regresión Logística***

Antes del ajuste de parámetros, se explora el comportamiento de las variables de forma manual.

- Se mide la *multicolinealidad* mediante el Factor de Inflación de la Varianza (VIF). El motivo de usar el VIF es determinar qué variables eliminar no solo por no ser significativas, sino porque pueden estar siendo explicadas por otras variables. Al retirar `job_level`, `total_working_years` y `business_travel_days_per_year`, el VIF máximo baja de 6,24 a 3,39.

- Las variables categóricas tampoco resultaban significativas en la primera pasada del modelo y se decide realizar un test conjunto de razón de verosimilitud. El resultado del test indica que no aportan una mejora significativa y se eliminan del modelo exploratorio.

Este proceso de prueba y error se puede repetir hasta eliminar lo que no es significativo, pero no es el mejor método, ya que eliminar variables buscando que todas sean significativas no implica una mejora del modelo. Por este motivo, la selección de variables se realiza mediante regularización partiendo del set de variables inicial, salvo `age` y `monthly_income`, sustituidas por `age_bin` y `log_income`.

Los parámetros se buscan mediante *Optuna*, en 50 intentos que maximizan el AUC-ROC de validación.

| Hiperparámetro | Qué controla | Valores probados | Elegido |
|---|---|---|---|
| `l1_ratio` | Tipo de regularización: L1 (Lasso) o L2 (Ridge) | 0 (L2) y 1 (L1) | 1 (L1) |
| `C` | Intensidad: a menor valor, más penalización | De 0,001 a 10 | 0,0955 |

El mejor resultado de cada regularización es prácticamente igual:

| Regularización | C | AUC train | AUC validación |
|---|---|---|---|
| L1 | 0,0955 | 0,775 | 0,768 |
| L2 | 0,0076 | 0,776 | 0,766 |

Se elige L1 por sencillez: lleva a cero los coeficientes que no aportan, mientras que L2 conserva todas las variables.

***Random Forest***

Previa optimización de parámetros mediante Optuna, se construye un modelo con los valores por defecto (100 árboles sin límite de crecimiento) para tener una referencia frente al modelo optimizado.

Una vez el modelo de referencia está construido, se lanza un estudio con Optuna, en 50 intentos que maximizan el AUC-ROC de validación, para encontrar los mejores parámetros. Se incluyen los hiperparámetros que controlan el crecimiento de los árboles (`max_depth` y `min_samples_leaf`), ya que el modelo base memoriza el conjunto de entrenamiento, junto con los que más influyen en este algoritmo:

| Hiperparámetro | Qué controla | Valores probados | Elegido |
|---|---|---|---|
| `n_estimators` | Número de árboles | De 100 a 500 | 100 |
| `max_depth` | Profundidad máxima de cada árbol | De 3 a 20 | 13 |
| `min_samples_leaf` | Número mínimo de empleados en cada hoja | De 1 a 50 | 21 |
| `max_features` | Proporción de variables que puede elegir cada división | De 0,1 a 1 | 0,255 |
| `class_weight` | Peso de cada clase de la variable objetivo | None y balanced | Balanced |

También se lanza una segunda búsqueda de parámetros para un nuevo modelo, que consiste en reducir el número de variables empleadas. Al tratarse de un modelo *caja negra*, sin coeficientes, se usa la librería *SHAP* para medir cuánto aporta cada variable a la predicción de cada empleado y ver cuáles son más relevantes.

![Importancia SHAP del Random Forest optimizado](../reports/figures/shap_random_forest.png)

Cada punto es un empleado: su posición indica si la variable le sube o le baja el riesgo de fuga, y el color indica si el valor de la variable es alto o bajo. A partir de la undécima variable, la aportación de cada una es mínima. Para no quedarnos con la perspectiva visual, se mide el AUC de validación del modelo con las variables más importantes:

| Número de variables | 5 | 8 | 10 | 11 | 13 | 15 | 20 | 36 |
|---|---|---|---|---|---|---|---|---|
| AUC validación | 0,751 | 0,759 | 0,761 | 0,763 | 0,762 | 0,762 | 0,761 | 0,760 |

A partir de 11 variables el AUC deja de mejorar y se estabiliza en torno a 0,76. Se seleccionan esas 11 variables, que acumulan cerca del 89% de la importancia SHAP. Al cambiar el número de variables también cambian los hiperparámetros óptimos, por lo que se lanza de nuevo el estudio con Optuna:

| Hiperparámetro | Qué controla | Valores probados | Elegido |
|---|---|---|---|
| `n_estimators` | Número de árboles | De 100 a 500 | 250 |
| `max_depth` | Profundidad máxima de cada árbol | De 3 a 20 | 8 |
| `min_samples_leaf` | Número mínimo de empleados en cada hoja | De 1 a 50 | 8 |
| `max_features` | Proporción de variables que puede elegir cada división | De 0,1 a 1 | 0,226 |
| `class_weight` | Peso de cada clase de la variable objetivo | None y balanced | Balanced |

Hay que tener en cuenta que las variables se seleccionan con SHAP sobre todo el conjunto de entrenamiento, el mismo que se usa después en la validación cruzada, por lo que el resultado del modelo reducido puede ser ligeramente optimista. La evaluación en test de la fase 5 lo comprobará.

Los resultados de cada modelo se presentan en la siguiente tabla:

| Modelo | Variables | AUC train | AUC validación |
|---|---|---|---|
| Base | 36 | 1,000 | 0,740 |
| Optimizado | 36 | 0,896 | 0,762 |
| Optimizado reducido | 11 | 0,918 | 0,765 |

Se puede ver cómo el modelo base sin optimizar capta parte del patrón (0,74 en validación), pero al no tener límites memoriza el conjunto de entrenamiento (1,00 en train).

Si se observan los resultados optimizados, frenar el crecimiento de los árboles a través del ajuste de parámetros evita que el modelo memorice los datos, dando como resultado una ligera mejora en la capacidad de generalización.

Los dos modelos optimizados obtienen resultados equivalentes, por lo que se elige el reducido: consigue el mismo rendimiento con 11 variables en lugar de 36, lo que facilita llevarlo a producción.

***XGBoost***

Al igual que con el Random Forest, primero se construye un modelo con los valores por defecto (100 árboles de profundidad 6 y `learning_rate` de 0,3) que sirve como referencia para los modelos optimizados.

Después se lanza un estudio con Optuna, en 50 intentos que maximizan el AUC-ROC de validación.

Los parámetros que se ajustan con este modelo cambian en relación al Random Forest. Aparece, entre otros, el `learning_rate`, la tasa de aprendizaje: cuánto aporta cada árbol nuevo a la predicción final. Con un valor bajo, cada árbol corrige solo una parte del error y hacen falta más árboles. El peso de las fugas se controla con `scale_pos_weight`, que se prueba sin peso (1) y con la proporción entre empleados que se quedan y que se van (4,58), equivalente al `class_weight='balanced'` del Random Forest.

| Hiperparámetro | Qué controla | Valores probados | Elegido |
|---|---|---|---|
| `n_estimators` | Número de árboles | De 100 a 1.000 | 400 |
| `max_depth` | Profundidad máxima de cada árbol | De 1 a 8 | 6 |
| `learning_rate` | Cuánto aporta cada árbol a la predicción final | De 0,005 a 0,3 | 0,007 |
| `subsample` | Proporción de empleados que usa cada árbol | De 0,5 a 1 | 0,902 |
| `min_child_weight` | Tamaño mínimo de cada hoja (similar a `min_samples_leaf`) | De 1 a 50 | 12 |
| `scale_pos_weight` | Peso de las fugas frente a los que se quedan | 1 y 4,58 | 1 |
| `colsample_bytree` | Proporción de variables que usa cada árbol | De 0,5 a 1 | 0,665 |

A diferencia del Random Forest, la optimización no limita la profundidad de los árboles: 6 es el valor por defecto. Lo que evita que el modelo memorice los datos es que aprende más despacio (`learning_rate` baja de 0,3 a 0,007) y exige hojas más grandes (`min_child_weight` = 12). La profundidad apenas influye: entre 5 y 8 el AUC de validación es prácticamente el mismo (de 0,762 a 0,763). Tampoco se elige dar más peso a las fugas (`scale_pos_weight` = 1), ya que no mejora el AUC.

Igual que con el Random Forest, se lanza una segunda búsqueda reduciendo el número de variables. Para saber qué variables se seleccionan, se calcula su importancia mediante *SHAP*:

![Importancia SHAP del XGBoost optimizado](../reports/figures/shap_xgboost.png)

El gráfico se lee igual que el del Random Forest. Las variables principales son prácticamente las mismas, aunque con algún cambio de orden. Para no quedarnos con la perspectiva visual, se mide el AUC de validación según el número de variables, que vuelve a estabilizarse a partir de 11:

| Número de variables | 5 | 8 | 10 | 11 | 13 | 15 | 20 | 36 |
|---|---|---|---|---|---|---|---|---|
| AUC validación | 0,758 | 0,763 | 0,764 | 0,766 | 0,764 | 0,765 | 0,763 | 0,762 |

Las diferencias a partir de 8 variables son de milésimas. Se seleccionan 11 para poder comparar con el Random Forest. Los resultados de la búsqueda de parámetros con las variables reducidas son:

| Hiperparámetro | Qué controla | Valores probados | Elegido |
|---|---|---|---|
| `n_estimators` | Número de árboles | De 100 a 1.000 | 400 |
| `max_depth` | Profundidad máxima de cada árbol | De 1 a 8 | 8 |
| `learning_rate` | Cuánto aporta cada árbol a la predicción final | De 0,005 a 0,3 | 0,005 |
| `subsample` | Proporción de empleados que usa cada árbol | De 0,5 a 1 | 0,830 |
| `min_child_weight` | Tamaño mínimo de cada hoja (similar a `min_samples_leaf`) | De 1 a 50 | 9 |
| `scale_pos_weight` | Peso de las fugas frente a los que se quedan | 1 y 4,58 | 1 |
| `colsample_bytree` | Proporción de variables que usa cada árbol | De 0,5 a 1 | 0,679 |

`max_depth` queda en el límite superior y `learning_rate` en el inferior. No es necesario ampliar los rangos, porque los dos se compensan (árboles más profundos que aportan menos cada uno) y el AUC no cambia con la profundidad. La selección de variables con SHAP tiene el mismo matiz que en el Random Forest: el resultado del modelo reducido puede ser ligeramente optimista.

Los resultados de cada modelo se presentan en la siguiente tabla:

| Modelo | Variables | AUC train | AUC validación |
|---|---|---|---|
| Base | 36 | 1,000 | 0,714 |
| Optimizado | 36 | 0,881 | 0,763 |
| Optimizado reducido | 11 | 0,884 | 0,767 |

El modelo base memoriza el conjunto de entrenamiento (1,00 en train) y queda por debajo del Random Forest base (0,714 frente a 0,740). La optimización mejora el AUC de validación en 5 puntos, aunque se mantiene una distancia de unos 12 puntos con el de entrenamiento. Los dos modelos optimizados son equivalentes, por lo que se elige el reducido por usar 11 variables en lugar de 36.

**Modelos entrenados**

***Regresión Logística L1***

El modelo conserva 16 de los 36 coeficientes. Los de mayor peso son:

| Variable | Coeficiente | Efecto sobre la fuga |
|---|---|---|
| `burnout_score` | 0,423 | Aumenta |
| `manager_support_score` | -0,308 | Reduce |
| `engagement_score` | -0,273 | Reduce |
| `years_since_promotion` | 0,187 | Aumenta |
| `overtime_hours_per_week` | 0,166 | Aumenta |
| `perceived_ai_job_risk` | 0,158 | Aumenta |
| `salary_hike_pct` | -0,128 | Reduce |
| `num_prior_companies` | 0,127 | Aumenta |

Estas ocho variables además coinciden con las que resultan significativas en la exploración manual. Todas las categóricas quedan fuera, tal como ocurrió con el test realizado.

***Random Forest optimizado reducido***

Como hemos indicado, el modelo elegido es el que obtiene los mismos resultados con 11 variables. Al no tener coeficientes, el peso de cada variable se mide con la importancia SHAP: el cambio medio, en probabilidad, que cada variable produce en el riesgo de un empleado. El efecto se obtiene a partir de la relación entre el valor de la variable y su valor SHAP.

| Variable | Importancia SHAP | Efecto sobre la fuga |
|---|---|---|
| `burnout_score` | 0,076 | Aumenta |
| `engagement_score` | 0,059 | Reduce |
| `manager_support_score` | 0,046 | Reduce |
| `overtime_hours_per_week` | 0,038 | Aumenta |
| `salary_hike_pct` | 0,027 | Reduce |
| `work_life_balance_score` | 0,026 | Reduce |
| `years_since_promotion` | 0,025 | Aumenta |
| `perceived_ai_job_risk` | 0,021 | Aumenta |
| `monthly_income` | 0,017 | Reduce |
| `performance_rating` | 0,011 | Reduce |
| `last_review_score` | 0,009 | Reduce |

Por ejemplo, `burnout_score` mueve de media 7,6 puntos la probabilidad de fuga de un empleado. Siete de las ocho variables con más peso en la regresión logística aparecen también aquí, todas con el mismo efecto; solo queda fuera `num_prior_companies`. Que dos modelos tan distintos coincidan en las variables relevantes da solidez a la interpretación. El Random Forest añade `work_life_balance_score`, `monthly_income` y las dos variables de evaluación del rendimiento (`performance_rating` y `last_review_score`).

***XGBoost optimizado reducido***

El modelo reducido obtiene resultados equivalentes a los del modelo con todas las variables. En caso de elegir este modelo, la puesta en producción tiene menor coste al usar menos datos, y también resulta más sencillo para el usuario final.

La importancia se calcula igual que en el Random Forest, pero en XGBoost los valores SHAP no están en probabilidad, sino en *log-odds*, la escala interna del modelo. Por eso los valores no se comparan con los del Random Forest; solo se compara el orden de las variables.

| Variable | Importancia SHAP (log-odds) | Efecto sobre la fuga |
|---|---|---|
| `burnout_score` | 0,359 | Aumenta |
| `engagement_score` | 0,232 | Reduce |
| `manager_support_score` | 0,161 | Reduce |
| `overtime_hours_per_week` | 0,130 | Aumenta |
| `years_since_promotion` | 0,114 | Aumenta |
| `salary_hike_pct` | 0,096 | Reduce |
| `perceived_ai_job_risk` | 0,090 | Aumenta |
| `monthly_income` | 0,078 | Reduce |
| `work_life_balance_score` | 0,068 | Reduce |
| `last_review_score` | 0,049 | Reduce |
| `years_at_company` | 0,048 | Reduce |

En comparación con el Random Forest, solo cambia una de las 11 variables: entra `years_at_company` y sale `performance_rating`. Las otras 10 se mantienen con el mismo efecto, y las cuatro primeras ocupan la misma posición, aunque hay algún cambio de orden en el resto. En `monthly_income` y `years_at_company` la relación entre el valor de la variable y su efecto es más débil que en el resto: en general reducen el riesgo, pero no en todos los empleados.

Que tres modelos tan distintos coincidan en casi todas las variables relevantes, y siempre con el mismo efecto, da solidez a la interpretación.

#### 4.4 Evaluar el modelo

**Evaluación técnica**

***Regresión logística L1***

Los resultados frente a los criterios definidos en el apartado 1.3 son:

| Criterio | Objetivo | Resultado | ¿Se cumple? |
|---|---|---|---|
| AUC-ROC | ≥ 0,80 | 0,767 | No |
| Recall | ≥ 80% | 80% | Sí, con umbral 0,14 |
| Precisión | Superar con claridad el 18% | 30% | Sí, aunque con muchas falsas alarmas |
| AUC-PR | Superar el modelo base (0,179) | 0,426 | Sí |

El AUC-ROC indica que, al escoger al azar un empleado que se va y otro que se queda, el modelo asigna más riesgo al que se va el 77% de las veces. Los valores de entrenamiento (0,775) y validación (0,768) son muy parecidos, por lo que no hay signos de sobreajuste. El resultado de validación varía alrededor de ±0,03 entre particiones, algo a tener en cuenta al comparar con otros modelos.

![Curva ROC de la regresión logística](../reports/figures/roc_logistica_l1.png)

Con el umbral de 0,14 se detecta a 502 de los 627 empleados que se van. A cambio, 1.185 empleados que se quedan aparecen señalados. Que este precio sea asumible depende de los costes de intervención, todavía sin definir.

Por este motivo, un único umbral puede no ser la mejor solución para el negocio. Como alternativa se plantean estratos de decisión, que agrupan a los empleados por nivel de riesgo para que RRHH decida hasta dónde actuar según su capacidad. Entre los 100 empleados con mayor riesgo, por ejemplo, el 61% se va realmente. Estos estratos se construirán con el modelo ganador.

En cuanto a la interpretación, el riesgo de fuga se asocia sobre todo al desgaste, a la falta de apoyo del responsable y al bajo compromiso. Se trata de una asociación y no de una causa: estos resultados orientan a RRHH, pero no aseguran que actuar sobre una variable evite la fuga.

***Random Forest optimizado reducido***

Los resultados frente a los criterios definidos en el apartado 1.3 son:

| Criterio | Objetivo | Resultado | ¿Se cumple? |
|---|---|---|---|
| AUC-ROC | ≥ 0,80 | 0,763 | No |
| Recall | ≥ 80% | 80% | Sí, con umbral 0,40 |
| Precisión | Superar con claridad el 18% | 30% | Sí, aunque con muchas falsas alarmas |
| AUC-PR | Superar el modelo base (0,179) | 0,410 | Sí |

Al igual que la regresión logística, el modelo no alcanza el objetivo de AUC-ROC. El AUC de entrenamiento (0,918) supera en unos 15 puntos al de validación (0,765), lo que indica cierto sobreajuste: el modelo se ajusta más al conjunto de entrenamiento que la regresión logística. Aun así, el resultado de validación es estable entre particiones (±0,026).

![Curva ROC del Random Forest frente a la regresión logística](../reports/figures/roc_random_forest.png)

La curva del Random Forest reducido queda prácticamente superpuesta a la de la regresión logística, mientras que la del modelo base queda por debajo, reflejo de lo que aporta la optimización.

El umbral sube de 0,14 a 0,40 respecto a la regresión logística. No se trata de una mejora: se debe a `class_weight='balanced'`, que da más peso a las fugas durante el entrenamiento y desplaza las probabilidades hacia arriba. Como el umbral se fija siempre para alcanzar un Recall del 80%, la comparación entre modelos no se ve afectada.

Con este umbral se detecta a 502 de los 627 empleados que se van, igual que con la regresión logística, y aparecen señalados 1.163 empleados que se quedan, frente a 1.185. La diferencia es mínima y entra dentro de la variación normal entre particiones. Lo mismo ocurre entre los 100 empleados con mayor riesgo, donde se va realmente el 60%, frente al 61% de la regresión logística.

En cuanto a la interpretación, el riesgo de fuga se asocia de nuevo sobre todo al desgaste, al bajo compromiso y a la falta de apoyo del responsable. Como en la regresión logística, se trata de una asociación y no de una causa.

***XGBoost optimizado reducido***

Los resultados frente a los criterios definidos en el apartado 1.3 son:

| Criterio | Objetivo | Resultado | ¿Se cumple? |
|---|---|---|---|
| AUC-ROC | ≥ 0,80 | 0,766 | No |
| Recall | ≥ 80% | 80% | Sí, con umbral 0,15 |
| Precisión | Superar con claridad el 18% | 30% | Sí, aunque con muchas falsas alarmas |
| AUC-PR | Superar el modelo base (0,179) | 0,405 | Sí |

Finalmente, XGBoost tampoco logra alcanzar el objetivo de 0,80 en AUC-ROC. También presenta cierto sobreajuste: el AUC de entrenamiento (0,884) supera en unos 12 puntos al de validación (0,767), algo menos que el Random Forest, pero muy por encima de la regresión logística. Igualmente, el resultado es estable entre particiones (±0,026).

![Curva ROC de los tres modelos](../reports/figures/roc_xgboost.png)

Las tres curvas se encuentran prácticamente superpuestas, lo que deja claro que los modelos tienen la misma capacidad para ordenar a los empleados por riesgo.

En esta ocasión el umbral vuelve a ser similar al de la regresión logística (0,15 frente a 0,14). Esto se debe a que la optimización elige no dar más peso a las fugas (`scale_pos_weight` = 1), por lo que las probabilidades se mantienen en torno a la tasa real de fuga (18%), igual que en la regresión logística. En el Random Forest, en cambio, `class_weight='balanced'` las desplaza hacia arriba.

Con este umbral se detecta a 502 de los 627 empleados que se van, igual que con los otros dos modelos, y aparecen señalados 1.154 empleados que se quedan, frente a 1.163 del Random Forest y 1.185 de la regresión logística. Entre los 100 empleados con mayor riesgo se va realmente el 61%, el mismo valor que en la regresión logística. De nuevo, las diferencias entran dentro de la variación normal entre particiones.

En cuanto a la interpretación, el riesgo de fuga se vuelve a asociar sobre todo al desgaste, al bajo compromiso y a la falta de apoyo del responsable, las mismas variables que en los otros dos modelos. Se trata, de nuevo, de una asociación y no de una causa.

**Comparación y ajuste**

| Modelo | AUC train | AUC validación | AUC-ROC OOF | AUC-PR OOF | Umbral | Recall | Precisión |
|---|---|---|---|---|---|---|---|
| Dummy | 0,500 | 0,500 | 0,499 | 0,179 | - | - | - |
| Logística L1 | 0,775 | 0,768 | 0,767 | 0,426 | 0,14 | 80% | 30% |
| Random Forest reducido | 0,918 | 0,765 | 0,763 | 0,410 | 0,40 | 80% | 30% |
| XGBoost reducido | 0,884 | 0,767 | 0,766 | 0,405 | 0,15 | 80% | 30% |

La regresión logística supera con claridad al modelo base, pero se queda por debajo del objetivo de AUC-ROC. Puede que un modelo lineal no capte toda la información o que las variables disponibles no den para más.

El Random Forest obtiene un resultado prácticamente igual al de la regresión logística: la diferencia de AUC-ROC (0,765 frente a 0,768) es menor que la variación entre particiones (±0,03), por lo que se considera un empate, y tampoco alcanza el 0,80 de AUC-ROC. Que un modelo capaz de captar relaciones no lineales e interacciones no mejore a la regresión logística apunta a que la limitación está en los datos más que en el algoritmo.

XGBoost lo confirma: con una forma de construir los árboles distinta a la del Random Forest, vuelve a quedarse en el mismo punto (0,767 frente a 0,768 de la regresión logística). Tres algoritmos muy distintos llegan al mismo techo, lo que refuerza la idea de que el límite está en la información que aportan las variables. Ajustar más los hiperparámetros no subiría ese techo; solo lo haría información nueva, como variables nuevas o mejor construidas.

A igualdad de resultados, cada modelo tiene sus ventajas: la regresión logística apenas muestra sobreajuste, tiene el AUC-PR más alto y sus coeficientes se interpretan de forma directa, mientras que el Random Forest y el XGBoost reducidos necesitan menos variables (11 frente a 16). 

### 5. Evaluación

#### 5.1 Evaluar los resultados

***Evaluación en términos de negocio***

El modelo elegido, la regresión logística L1 (ver *Modelos aprobados*), se evalúa sobre el conjunto test, formado por 1.500 empleados que no han intervenido ni en el entrenamiento ni en la comparación de modelos. El test se utiliza una sola vez y con el umbral fijado en la fase 4 (0,14), sin volver a ajustarlo, de modo que los resultados no estén influidos por estos datos.

| Criterio | Objetivo | Validación (OOF) | Test | ¿Se cumple? |
|---|---|---|---|---|
| AUC-ROC | ≥ 0,80 | 0,767 | 0,807 | No de forma fiable (ver lectura) |
| Recall | ≥ 80% | 80,1% | 83,6% | Sí |
| Precisión | Superar con claridad el 18% | 29,8% | 31,6% | Sí |
| AUC-PR | Superar el modelo base (0,179) | 0,426 | 0,483 | Sí |

Los resultados en test son iguales o superiores a los de validación, por lo que el modelo generaliza: no ha memorizado a los empleados del entrenamiento. Sin embargo, un resultado mejor en test no significa que el modelo sea mejor de lo esperado. El test es una única muestra de 1.500 empleados y su resultado varía según los empleados que la formen; en la validación cruzada, el AUC ya variaba unas ±0,03 entre particiones. Por este motivo, la estimación de referencia sigue siendo la de validación (0,767), que es la media de cinco particiones, y no puede afirmarse que se alcance el objetivo de 0,80.

![Matriz de confusión en test](../reports/figures/matriz_confusion_test.png)

De los 1.500 empleados del test se van 268. Con el umbral de 0,14, el modelo señala a 709, entre los que se encuentran 224 de los que se van; se le escapan 44. A cambio, 485 de los señalados no tenían intención de irse.

*Estratos de riesgo*

Para que RRHH pueda priorizar, los empleados se agrupan en cuatro estratos según su probabilidad de fuga. Los cortes se fijan de antemano: el primero es el umbral de decisión y los demás son valores redondos.

| Estrato | Probabilidad | Empleados | Fugas | Tasa de fuga |
|---|---|---|---|---|
| Bajo | < 0,14 | 791 | 44 | 5,6% |
| Medio | 0,14 - 0,30 | 451 | 99 | 22,0% |
| Alto | 0,30 - 0,50 | 185 | 77 | 41,6% |
| Muy alto | ≥ 0,50 | 73 | 48 | 65,8% |

La tasa de fuga crece de forma clara de un estrato al siguiente, lo que confirma que el modelo ordena bien a los empleados por riesgo. En el estrato Muy alto se van 2 de cada 3 empleados, frente al 18% de la plantilla, mientras que en el estrato Bajo apenas se va 1 de cada 20.

*Escenarios de umbral*

El umbral de 0,14 responde al criterio técnico de detectar al menos el 80% de las fugas, pero no tiene por qué ser el que mejor se adapte a la capacidad de RRHH. La siguiente tabla muestra qué ocurre en test con distintos umbrales:

| Umbral | Señalados | Fugas detectadas | Falsas alarmas | Recall | Precisión |
|---|---|---|---|---|---|
| 0,10 | 941 | 250 | 691 | 93,3% | 26,6% |
| 0,14 | 709 | 224 | 485 | 83,6% | 31,6% |
| 0,20 | 478 | 183 | 295 | 68,3% | 38,3% |
| 0,30 | 258 | 125 | 133 | 46,6% | 48,4% |
| 0,40 | 137 | 78 | 59 | 29,1% | 56,9% |
| 0,50 | 73 | 48 | 25 | 17,9% | 65,8% |

Al subir el umbral, la lista de empleados a estudiar se acorta y la precisión aumenta, pero se escapan más fugas. Con un umbral de 0,50, por ejemplo, RRHH solo tendría que estudiar a 73 empleados y acertaría en 2 de cada 3, pero detectaría menos de una de cada cinco fugas. Esta elección corresponde a RRHH según sus recursos, y es la que podrá ajustar en el cuadro de mando.

*Criterio de éxito del negocio*

El objetivo definido en el apartado 1.1 es reducir la tasa de rotación del 18% al 14%. Trasladado al conjunto test, el 14% de 1.500 empleados son 210 fugas, por lo que habría que evitar 58 de las 268. Como el modelo detecta a 224, las medidas de retención tendrían que retener a 1 de cada 4 empleados detectados (26%) para alcanzar el objetivo.

El modelo, por tanto, no garantiza el objetivo por sí solo, pero lo hace alcanzable si las medidas de RRHH logran esa eficacia. Esta cifra es una estimación: como se indicó en el apartado 1.2, al no existir una intervención real no puede comprobarse. Además, si solo se actúa sobre los perfiles que compensa retener, la eficacia necesaria será mayor.

*Coste-beneficio*

Para saber si compensa actuar, se calcula para cada empleado señalado el beneficio esperado de aplicarle una medida de retención:

**Beneficio esperado = p × e × C_sustitución − C_intervención**

- **p**: probabilidad de fuga que asigna el modelo.
- **e**: eficacia de la medida, es decir, la proporción de empleados que iban a irse y que la medida consigue retener.
- **C_sustitución**: coste de sustituir al empleado si se va.
- **C_intervención**: coste de la medida de retención.

La medida se paga a todos los señalados, también a los que no pensaban irse, mientras que lo que se gana depende de la probabilidad de cada uno. De este modo, el coste de las falsas alarmas queda incluido en el cálculo.

Tal como se indicó en el apartado 1.1, el coste de sustitución depende del puesto y de la experiencia del empleado. Se expresa en meses de salario:

**Meses = 4 + 1,5 × (nivel del puesto − 1) + 0,3 × años en la empresa (hasta un máximo de 10)**

**C_sustitución = salario mensual × meses**

Así, sustituir a un empleado de nivel 1 recién incorporado cuesta 4 meses de su salario, y a uno de nivel 5 con 10 o más años en la empresa, 13 meses. En el conjunto test, la media es de 8,8 meses. Como el salario ya aumenta con el nivel del puesto, los coeficientes se mantienen moderados para no valorar dos veces lo mismo.

Al no disponer de datos reales de la empresa, todos los valores son supuestos que deberán acordarse con RRHH:

| Supuesto | Valor |
|---|---|
| Meses base de sustitución | 4 |
| Meses adicionales por nivel del puesto | 1,5 |
| Meses adicionales por año en la empresa (máximo 10 años) | 0,3 |
| Eficacia de la medida (e) | 30% |
| Coste de la medida por empleado (C_intervención) | 1.500 € |

Con estos supuestos, los resultados en test para cada umbral son:

| Umbral | Señalados | Fugas esperadas | Fugas reales | Coste de las medidas | Beneficio esperado | Beneficio real |
|---|---|---|---|---|---|---|
| 0,10 | 941 | 236 | 250 | 1,41 M€ | 2,84 M€ | 3,15 M€ |
| 0,14 | 709 | 208 | 224 | 1,06 M€ | 2,62 M€ | 2,98 M€ |
| 0,20 | 478 | 169 | 183 | 0,72 M€ | 2,24 M€ | 2,54 M€ |
| 0,30 | 258 | 115 | 125 | 0,39 M€ | 1,63 M€ | 1,73 M€ |
| 0,40 | 137 | 74 | 78 | 0,21 M€ | 1,09 M€ | 1,14 M€ |
| 0,50 | 73 | 46 | 48 | 0,11 M€ | 0,68 M€ | 0,72 M€ |

Las fugas esperadas son la suma de las probabilidades de los empleados señalados, y el beneficio esperado se calcula con esas probabilidades. Es la información de la que dispondrá RRHH en el cuadro de mando, donde no se sabe qué empleados se irán. En test sí se conocen las fugas reales, lo que permite comprobar si estas estimaciones son fiables.

Las fugas esperadas se quedan por debajo de las reales en todos los umbrales, entre un 4% y un 8%, y lo mismo ocurre con el beneficio. Por tanto, las probabilidades del modelo son realistas y sus estimaciones son prudentes: prometen algo menos de lo que ocurre en realidad.

En cuanto al beneficio, con estos supuestos todos los umbrales son rentables y el beneficio aumenta cuanto más bajo es el umbral. Esto se debe a que sustituir a un empleado (de media, 8,8 meses de salario) cuesta mucho más que la medida de retención. En este caso, el límite para actuar no lo marca el dinero, sino la capacidad de RRHH para estudiar cada caso. Si la medida fuera más cara o menos eficaz, el resultado cambiaría, por lo que estos parámetros se podrán ajustar en el cuadro de mando.

Por último, con la eficacia supuesta del 30%, las medidas evitarían unas 62 de las 208 fugas esperadas con el umbral de 0,14. La rotación bajaría de 268 a unas 206 fugas, un 13,7% de la plantilla, por debajo del objetivo del 14%.

***Modelos aprobados***

Ninguno de los modelos alcanza en validación el objetivo de AUC-ROC de 0,80. Como se ha visto en el apartado 4.4, tres algoritmos muy distintos llegan al mismo resultado, por lo que se trata de una limitación de la información que aportan los datos y no de un fallo del modelo. No alcanzar esta cifra no impide que el modelo sea útil para el negocio, como muestran los estratos de riesgo.

Para elegir entre ellos se fija un criterio de desempate antes de consultar el conjunto test: si la diferencia de AUC-ROC de validación entre dos modelos es menor que su variación entre particiones (±0,03), se consideran equivalentes y se elige el más sencillo e interpretable. Las diferencias entre los tres modelos (de 0,765 a 0,768) están muy por debajo de esa variación.

Por este motivo, el modelo aprobado para producción es la regresión logística L1, por las siguientes razones:

- Sus coeficientes se interpretan de forma directa, lo que permite explicar a RRHH por qué se señala a un empleado.
- Es el modelo que menos sobreajusta (0,775 en entrenamiento frente a 0,768 en validación).
- Tiene el AUC-PR más alto (0,426).
- Al entrenarse sin pesos, sus probabilidades se mantienen en torno a la tasa real de fuga, lo que permite usarlas directamente para estimar el número de fugas esperadas en el cuadro de mando.

Como contrapartida, utiliza 16 variables frente a las 11 de los modelos de árboles reducidos.

#### 5.2 Revisar el proceso

***Revisión del proceso***

A continuación se repasa todo el trabajo desarrollado hasta el momento, como control de calidad: qué se hizo bien, qué errores se corrigieron por el camino, qué quedó sin hacer y qué limitaciones tienen los resultados.

*Desarrollo del proyecto*

En primer lugar, se realizó la exploración inicial para ver qué se podía y qué no se podía hacer con los datos objeto de estudio. Una vez planteadas las preguntas y respondidas mediante la exploración, se separaron los datos en dos conjuntos: uno de entrenamiento y otro de prueba (test).

Con los conjuntos separados, comenzó la fase de modelado. En ella se desarrollaron 3 algoritmos, uno lineal y dos no lineales, y cada uno requirió un tratamiento de los datos diferente.

*Buenas prácticas aplicadas*

- El conjunto test se apartó desde el principio y se ha usado una sola vez, en el apartado 5.1, con el modelo ya elegido.
- Durante el modelado solo se empleó el conjunto de entrenamiento, dividido en 5 particiones estratificadas mediante validación cruzada. Todos los modelos usaron las mismas particiones, y las métricas se calcularon con las predicciones fuera de partición (OOF), lo que da resultados más robustos que una única separación.
- Se fijaron semillas para que los resultados sean reproducibles y para que todos los modelos trabajen exactamente con los mismos datos.
- Un modelo base (`Dummy`) sirvió como referencia mínima que cualquier modelo debía superar.
- El preprocesado (escalado y codificación) va dentro del `Pipeline`, de modo que en cada partición se aprende solo con los datos de entrenamiento y no hay fuga de información.
- El umbral y el criterio de desempate entre modelos se fijaron antes de mirar el test.

*Errores detectados y corregidos*

- En XGBoost, `scale_pos_weight` quedaba fuera de la búsqueda con Optuna, por lo que el modelo evaluado no era el ganador de la búsqueda. Se incorporó como un hiperparámetro más.
- En algunas búsquedas, el ganador quedaba en el borde del rango definido. Se ampliaron los rangos cuando el límite era propio y no natural del algoritmo.
- La función objetivo del Random Forest contenía erratas en los nombres y en los tipos de algunos hiperparámetros, que se corrigieron antes de dar los resultados por buenos.
- La selección de variables paso a paso en la regresión logística resultó inestable y se sustituyó por la regularización L1/L2.

*Pasos no realizados*

- `LightGBM`: se descartó, porque los dos modelos de árboles ya daban resultados prácticamente iguales y un cuarto empate no cambiaría la decisión.
- Calibración formal de las probabilidades: no se realizó, aunque en la práctica queda cubierta, ya que en test la suma de las probabilidades (268,6) coincide con las fugas reales (268).
- `class_weight` en la regresión logística: no se probó. En el Random Forest y en XGBoost el peso de las clases no mejoró el AUC, por lo que no se espera un cambio relevante.
- Disponibilidad de las variables 3 meses antes de la revisión: en el apartado 1.2 se indicó que se revisaría, pero no se ha comprobado. Variables como `last_review_score`, `salary_hike_pct` o `performance_rating` dependen del momento en que se registran, y se debe confirmar con RRHH antes del despliegue.

*Limitaciones*

- El objetivo era llegar a 0,80 de AUC-ROC en validación, y ningún modelo lo ha logrado (0,767). Esta limitación se atribuye a los datos y no a los modelos, ya que los tres algoritmos muestran resultados muy parejos.
- En los modelos de árboles reducidos, las variables se eligieron con SHAP sobre todo el conjunto de entrenamiento, por lo que su resultado es algo optimista.
- El test es una sola muestra de 1.500 empleados, y sus resultados pueden variar en torno a ±0,03.
- Los costes de sustitución y de intervención, y la eficacia de las medidas, son supuestos que no se han validado con RRHH.
- En el despliegue, el modelo se aplicará a los mismos 5.000 empleados con los que se entrena, por lo que las probabilidades serán algo optimistas.

*Mejoras posibles*

- Crear nuevas variables a partir de las ya disponibles (*feature engineering*) o incorporar datos nuevos, como encuestas de clima laboral, para intentar alcanzar o superar el 0,80 de AUC.
- Validar con RRHH los supuestos de costes y eficacia.
- Realizar un piloto con grupo de control (actuar sobre una parte de los empleados señalados y no sobre otra) para medir la eficacia real de las medidas y comprobar el objetivo del 14%.
- Reentrenar el modelo periódicamente para que no pierda vigencia.

#### 5.3 Determinar los próximos pasos

***Lista de acciones posibles***

Tras la evaluación, hay tres caminos posibles:

1. **Pasar al despliegue**: entrenar el modelo final y montar la solución en Power BI, que será el apartado tangible para RRHH.
2. **Iterar de nuevo**: volver a fases anteriores, por ejemplo para probar nuevos modelos como `LightGBM`, ajustar `class_weight` en la regresión logística o crear nuevas variables.
3. **Iniciar un nuevo proyecto**: recoger datos nuevos, como encuestas de clima laboral o historial de ausencias, que permitan elevar el techo del modelo.

***Decisión y justificación***

Se decide pasar al despliegue con la regresión logística L1. Los motivos son los siguientes:

- El modelo generaliza: en test iguala o mejora los resultados de validación en todas las métricas.
- Cumple el objetivo de negocio: con el umbral de 0,14 detecta el 84% de las fugas, y con una eficacia del 30% la rotación bajaría al 13,7%, por debajo del 14% buscado.
- Es rentable en todos los umbrales estudiados, por lo que el límite real lo marca la capacidad de RRHH para actuar.
- Seguir iterando no es productivo: tres algoritmos distintos se quedan en el mismo techo, de modo que el límite está en los datos y no en el modelo. Probar `LightGBM` o ajustar la regresión logística no cambiaría la decisión.

La decisión queda sujeta a dos condiciones previas: confirmar con RRHH que las variables del modelo están disponibles 3 meses antes de la revisión y validar los supuestos de costes. Las mejoras que requieren datos nuevos quedan como un posible proyecto futuro.


### 6. Despliegue