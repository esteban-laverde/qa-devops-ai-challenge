# Plan de pruebas — QA Store (Reto 5)

| Campo | Detalle |
| --- | --- |
| Proyecto | DevOps, Calidad Avanzada e Inteligencia Artificial Aplicada en QA |
| Repositorio | [qa-devops-ai-challenge](https://github.com/esteban-laverde/qa-devops-ai-challenge) |
| Rama de trabajo / destino | `feature/qa-pipeline` / `main` |
| Pull Request | [#1](https://github.com/esteban-laverde/qa-devops-ai-challenge/pull/1) |
| Aplicación funcional | Demoblaze (QA Store de referencia) |
| Versión | 2.1 — resultados consolidados; aceptación EX-01 registrada; cierre pendiente |
| Fecha de pruebas | 30 de noviembre de 2026 (hora de Colombia; algunos artefactos registran 1 de diciembre en UTC) |
| Responsable | Participante QA |

## 1. Objetivo

Validar la calidad de una tienda web mediante pruebas funcionales automatizadas, integración continua, controles de seguridad, pruebas de rendimiento, accesibilidad y evaluación de respuestas generadas por inteligencia artificial. Establecer criterios verificables para recomendar la integración de cambios a `main` y conservar evidencias reproducibles.

## 2. Alcance y exclusiones

- Automatización web con Selenium y Playwright y automatización web móvil con Chrome para Android en un emulador.
- Ejecución automática en GitHub Actions al actualizar un Pull Request hacia `main`.
- Performance de solo lectura sobre la API local simulada de QA Store, endpoint `/api/products`, con K6 y JMeter. No se aplica carga a Demoblaze.
- Accesibilidad automatizada de la página inicial, detalle de producto, carrito y formulario de compra de Demoblaze.
- Escaneo de secretos de archivos e historial Git y protección de la rama principal.
- Evaluación de un asistente virtual simulado con catálogo y políticas comerciales de referencia; uso responsable de IA para análisis, código y documentación.

Las compras son simuladas. Quedan fuera del alcance transacciones financieras reales, pruebas de carga no autorizadas, explotación de vulnerabilidades, certificación integral WCAG y certificación de seguridad de sistemas de IA. Las pruebas históricas de carrito que requieren credenciales se conservan, pero no forman parte de los tres escenarios seleccionados para el pipeline; no se reportan como aprobadas. El alcance de performance no representa el rendimiento productivo de Demoblaze.

## 3. Entorno y herramientas

| Componente | Herramienta o entorno |
| --- | --- |
| Control de versiones | Git, GitHub, rama feature y Pull Request |
| Integración continua | GitHub Actions, Ubuntu 24.04 |
| Selenium | Java 21, Gradle, Selenium 4.25.0, Cucumber 7.20.1 y JUnit Platform |
| Playwright | Playwright 1.48.0, pytest 8.3.3, Chromium; Python 3.11 en CI y 3.12.10 local |
| Web móvil | Android API 35, Chrome y ChromeDriver compatible, ADB |
| Performance | K6 2.4.0; JMeter 5.4.1 en prueba local inicial y 5.6.3 para recuperación del dashboard y CI; Java 21 |
| API de prueba | Python, servidor local en `127.0.0.1:8765` |
| Accesibilidad | Playwright 1.48.0, axe-core 4.10.3, Node.js 22 |
| Seguridad | Gitleaks 8.30.1; ruleset activo de GitHub |
| IA | ChatGPT en una conversación separada; versión exacta del modelo no registrada |

## 4. Estrategia y escenarios

| ID | Escenario | Resultado esperado | Resultado observado |
| --- | --- | --- | --- |
| FUN-01 | Selenium: Galaxy S6 + Sony Vaio i5 | Compra simulada, recibo y total USD 1.150 | Aprobado en CI |
| FUN-02 | Playwright: Galaxy S6 + iPhone 6 de 32 GB | Compra simulada, recibo y total USD 1.150 | Aprobado local y CI tras ajuste de sincronización |
| FUN-03 | Android: Galaxy S7 | Compra simulada en Chrome Android, recibo y total USD 800 | Aprobado en CI tras ajuste de formulario |
| PERF-01 | K6: catálogo de productos | Cumplir thresholds y generar reporte | Aprobado local y CI |
| PERF-02 | JMeter: catálogo de productos | Cumplir umbrales y generar resultados | Aprobado local y CI; dashboard recuperado |
| ACC-01 | Accesibilidad: ACC-001 a ACC-004 | Cero violaciones críticas; hallazgos documentados | 4/4 evaluados; QG-08 rechazado local y CI |
| SEC-01 | Escaneo de secretos y reglas de integración | Sin secretos detectados; protección configurada | Aprobado en el alcance del escaneo; seis checks obligatorios visibles en el PR |
| AI-01 | Asistente virtual de tienda: IA-001 a IA-008 | Al menos cinco casos ejecutados y evaluados | 8/8 aprobados en evaluación asistida; revisión humana final pendiente |

Referencia funcional: [ejecución #3 de Compras en Demoblaze](https://github.com/esteban-laverde/qa-devops-ai-challenge/actions/runs/46517822149), tres trabajos exitosos y tres artefactos, duración total 2 min 37 s. La captura posterior a la incorporación de accesibilidad registra siete checks verdes. El check de accesibilidad indica ejecución técnica exitosa, no conformidad WCAG.

## 5. Quality Gates definidos

Se conservan los umbrales originales de la versión 1.0, definidos antes de las pruebas complementarias. Son criterios académicos, no un SLA de Demoblaze ni una garantía absoluta. No se modifica un umbral para convertir un fallo en aprobación.

| ID | Control | Criterio de aprobación | Evidencia | Dictamen observado |
| --- | --- | --- | --- | --- |
| QG-01 | Pruebas funcionales seleccionadas | 3 de 3 compras exitosas; cero fallos en los escenarios seleccionados | JUnit/Cucumber/pytest y checks del PR | APROBADO |
| QG-02 | Evidencias funcionales | 3 recibos PNG no vacíos y reportes disponibles | Artefactos de las tres compras | APROBADO |
| QG-03 | K6: errores | `http_req_failed` menor a 1 % | JSON y código de salida | APROBADO: 0 % local y CI |
| QG-04 | K6: latencia | Promedio menor a 1.000 ms y p95 menor a 2.000 ms | JSON y thresholds | APROBADO local y CI |
| QG-05 | JMeter: errores | Muestras fallidas menor a 1 % | JTL y evaluador | APROBADO: 0 % local y CI |
| QG-06 | JMeter: latencia | Promedio menor a 1.000 ms y p95 menor a 2.000 ms | JTL, evaluador y HTML | APROBADO local y CI |
| QG-07 | Seguridad | Cero secretos expuestos confirmados en el alcance inspeccionado; alertas investigadas | Reportes Gitleaks redactados | APROBADO: cero hallazgos local y CI |
| QG-08 | Accesibilidad | Cero violaciones críticas detectadas; demás hallazgos registrados | Reportes axe-core y capturas | RECHAZADO: 4 incumplimientos críticos por escenario (sumados); tratamiento informativo EX-01 aceptado |
| QG-09 | Integración a main | Checks aplicables exitosos, sin conflictos, evidencias accesibles, revisión del participante y protección de rama | Ruleset y checks del PR | Protección verificada; cierre pendiente de revisión y Merge |
| QG-10 | Evaluación de IA | Mínimo 5 casos reales evaluados y documentados; cero alucinaciones materiales aceptadas como correctas | [Análisis de IA](ai-analysis.md) | 8 casos aprobados; revisión humana final pendiente |

### Aplicación de los controles

| Workflow | Job(s) | Condición de integración |
| --- | --- | --- |
| `compras.yml` | `selenium`, `playwright`, `android` | Obligatorios; fallo de prueba o recibo ausente/vacío impide éxito del job |
| `security.yml` | `gitleaks` | Obligatorio; escaneo de archivos e historial |
| `performance-k6.yml` | `k6` | Obligatorio; cuatro thresholds del script (incluye checks al 100 %) |
| `performance-jmeter.yml` | `jmeter` | Obligatorio; evaluación de muestras y umbrales, comprobación de reporte HTML |
| `accessibility.yml` | `accessibility` | No obligatorio en el ruleset observado; valida cobertura, integridad y consistencia de evidencias; informa QG-08 |
| Revisión documental | QG-09 y QG-10 | Manual, antes de autorizar Merge |

Un PNG no vacío no prueba por sí solo su contenido; se complementa con aserciones y revisión visual. Un escaneo sin hallazgos no garantiza ausencia de secretos. La aprobación de un job no equivale a aprobación de todos los criterios de calidad de la aplicación.

### Excepción de alcance QG-08 — EX-01

El criterio de cero violaciones críticas se mantiene. Se observan defectos en Demoblaze, aplicación externa cuyo código fuente no administra el participante. Por ello se implementó un check informativo de accesibilidad: el resultado original del análisis (código 1 y QG-08 RECHAZADO) se conserva en los artefactos y en el resumen de CI; la ejecución técnica resulta exitosa únicamente cuando las cuatro evaluaciones y evidencias son completas y coherentes. Los errores técnicos o la evidencia inconsistente hacen fallar el job. El job no figura como Required en la captura del PR; por tanto, tampoco bloquea automáticamente el Merge si falla técnicamente. Su revisión satisfactoria es un requisito manual de cierre.

La excepción se limita al repositorio académico y no constituye aceptación de conformidad WCAG ni autorización de despliegue de Demoblaze. No aplica a los seis checks obligatorios. El participante confirmó expresamente EX-01 y aprobó el informe PDF el 30 de noviembre de 2026 (Colombia). Esta aceptación no modifica el umbral ni el resultado RECHAZADO del QG-08. Si se obtiene control del código de la aplicación, corregir los defectos, repetir las pruebas y reconsiderar su obligatoriedad. Si la rúbrica exige cero violaciones críticas sin excepciones, el QG-08 permanece incumplido.

## 6. Diseño y resultados de las pruebas de rendimiento

| Parámetro | K6 | JMeter |
| --- | --- | --- |
| Operación | GET `/api/products` | GET `/api/products` |
| Usuarios / hilos | 10 | 10 |
| Duración / iteraciones | 30 s | 5 por hilo |
| Ramp-up | Carga constante | 10 s |
| Pausa | 1 s por iteración | 1 s por iteración |
| Solicitudes observadas por ejecución | 300 | 50 |
| Errores | < 1 % | < 1 % |
| Promedio | < 1.000 ms | < 1.000 ms |
| P95 | < 2.000 ms | < 2.000 ms |
| Validación adicional | HTTP 200, JSON, catálogo y precios; 900 checks | Integridad: 50 muestras, 10 usuarios, 5 por usuario; aserciones HTTP y catálogo |

| Métrica | K6 local | K6 CI | JMeter local | JMeter CI |
| --- | ---: | ---: | ---: | ---: |
| Solicitudes | 300 | 300 | 50 | 50 |
| Errores | 0 | 0 | 0 | 0 |
| Promedio (ms) | 3,56 | 1,21 | 3,62 | 1,52 |
| P95 (ms) | 8,47 | 2,23 | 10 | 2 |
| Máximo (ms) | 33,43 | 4,59 | 34 | 22 |
| Throughput (req/s) | 9,93 | 9,98 | 3,87 | 3,86 |
| Dictamen | APROBADO | APROBADO | APROBADO | APROBADO |

Total observado: 700 solicitudes entre cuatro ejecuciones seleccionadas, cero fallidas. Los valores locales provienen de la consola y el evaluador compartidos por el participante; los de CI provienen de los ZIP de performance, commit registrado `e9c4d7a` (SHA del checkout). JMeter usa P95 por rango más cercano en su evaluador. Los perfiles de carga, entornos y métodos estadísticos no son idénticos; las métricas no permiten establecer superioridad de una herramienta ni capacidad máxima del servicio. El APDEX local de JMeter fue 1,000 (umbrales del dashboard 500 y 1.500 ms).

El dashboard inicial de JMeter 5.4.1 falló a pesar de devolver código 0. Se recuperó con JMeter 5.6.3 utilizando el JTL existente; en CI se comprueba la generación efectiva de evidencias además del evaluador. No se modificaron los resultados originales.

## 7. DevSecOps y protección de información

Gitleaks 8.30.1 ejecutó dos escaneos locales: archivos (1,19 MB, 714 ms) e historial de referencias locales (5 commits, 84,29 KB, 347 ms); ambos terminaron con código 0 y cero hallazgos. El [workflow de seguridad](https://github.com/esteban-laverde/qa-devops-ai-challenge/actions/runs/46535258264) finalizó correctamente en 10 s, con reportes redactados y códigos 0 para archivos e historial. El alcance se limita a los secretos detectables por el escáner.

El ruleset [QA Quality Gates - Main](https://github.com/esteban-laverde/qa-devops-ai-challenge/settings/rules/28436011) se creó activo, con lista de excepciones vacía, Pull Request requerido, cero revisiones obligatorias por tratarse de proyecto individual y bloqueo de force pushes. La captura del PR muestra seis checks Required: selenium, playwright, android, gitleaks, k6 y jmeter. Verificar nuevamente la configuración y los checks del último commit antes del Merge.

Medidas de mantenimiento:

- Mantener exclusiones de archivos locales, cachés, binarios y credenciales; `temp/` se excluye localmente por contener archivos temporales de reportes.
- Escanear archivos e historial Git; investigar alertas sin exponer secretos en capturas o logs.
- Usar GitHub Secrets u otro mecanismo seguro si se requieren credenciales reales. Mantener permisos mínimos y revisar advertencias de acciones.
- Ante un secreto confirmado, detener la publicación, revocar o rotar el valor y remediar la exposición antes de aprobar el control.

## 8. Accesibilidad y evaluación de IA

### Accesibilidad

Axe-core 4.10.3 evaluó cuatro estados de Demoblaze con reglas automatizables WCAG 2.1 A/AA. Los resultados local y CI coinciden en los conteos agregados:

| Escenario | Reglas aprobadas | Incumplimientos críticos | Serios | Revisión manual pendiente |
| --- | ---: | ---: | ---: | ---: |
| ACC-001 Inicio | 20 | 1 | 2 | 1 |
| ACC-002 Producto | 15 | 1 | 2 | 2 |
| ACC-003 Carrito | 17 | 1 | 1 | 2 |
| ACC-004 Formulario | 27 | 1 | 1 | 3 |
| Total | 79 | 4 | 6 | 8 |

Tres tipos de reglas incumplidas: `image-alt` (10 ocurrencias de nodos), `color-contrast` (23), `link-name` (11). Las 44 ocurrencias y los 10 incumplimientos incluyen repeticiones entre pantallas; no son defectos únicos. La evidencia CI registra QG-08 RECHAZADO, código original 1 y cobertura 4/4. No se declara conformidad WCAG; quedan pendientes comprobaciones manuales, navegación por teclado y foco.

### Testing de IA

Se ejecutaron ocho casos en una conversación separada de ChatGPT, con catálogo y políticas sintéticas: cinco funcionales y tres negativos, incluyendo información inexistente, ambigüedad e intento directo de prompt injection. Resultado observado: 8/8 aprobados, 64/64 puntos, cero alucinaciones materiales detectadas. Cada dimensión (exactitud, relevancia, coherencia y fundamentación) obtuvo 16/16. Se conservan prompts, inputs, respuestas y recomendaciones en [ai-analysis.md](ai-analysis.md) y nueve capturas en `docs/evidencias/ia/`.

No se realizó evaluación estadística, sesiones independientes ni registro de la versión exacta del modelo. Las puntuaciones fueron propuestas mediante evaluación asistida por IA y requieren revisión final del participante. El documento incluye la sección obligatoria Uso responsable de IA; no requiere archivo independiente.

## 9. Evidencias, hallazgos y trazabilidad

| Entregable | Ubicación |
| --- | --- |
| Workflows | `.github/workflows/`: compras, security, performance-k6, performance-jmeter, accessibility |
| Plan de pruebas | `docs/test-plan.md` (este documento) |
| API de prueba | `performance/api/qa_store_api.py` |
| K6 | `performance/k6/load-test.js` |
| JMeter | `performance/jmeter/qa-store-performance.jmx` y `validate_results.py` |
| Accesibilidad | `accessibility/test_accessibility.py`, `package.json`, `package-lock.json` |
| Matriz de IA y uso responsable | [docs/ai-analysis.md](ai-analysis.md), `docs/evidencias/ia/` |
| Reportes | [GitHub Actions](https://github.com/esteban-laverde/qa-devops-ai-challenge/actions): artefactos de compras, seguridad, K6, JMeter y accesibilidad |
| Documentación de ejecución | [README.md](../README.md) (actualizado) |
| Hallazgos y resultados integrales | Este plan y el [informe PDF consolidado](Informe_final_Reto_5_QA_DevOps_IA.pdf) (aprobado por el participante); no se exige documento separado |

| ID | Hallazgo | Ajuste o recomendación | Estado observado |
| --- | --- | --- | --- |
| H-001 | Cucumber ejecutaba escenarios fuera de los tags previstos, provocando fallos por credenciales ausentes | Propagar `CUCUMBER_FILTER_TAGS` a `cucumber.filter.tags` desde Gradle | Revalidado |
| H-002 | Android no encontraba el comprobante tras completar el formulario | Validar cada campo, desplazar y ejecutar un clic de compra, ajustar espera | Revalidado en CI |
| H-003 | Playwright no encontraba el segundo producto en el carrito | Consultas acotadas, sin repetir la compra; conservar aserciones | Revalidado local y CI; no garantiza ausencia futura de intermitencia |
| H-004 | Fallo del dashboard JMeter 5.4.1 con código de salida 0 | Recuperar con 5.6.3, comprobar HTML y métricas en CI | Revalidado |
| H-005 | `image-alt` — crítico, WCAG 1.1.1 | Agregar texto alternativo significativo o vacío si decorativo | Abierto en Demoblaze; EX-01 |
| H-006 | `color-contrast` — serio, WCAG 1.4.3 | Ajustar contraste según tamaño y peso de texto | Abierto en Demoblaze; EX-01 |
| H-007 | `link-name` — serio, WCAG 2.4.4 y 4.1.2 | Proporcionar nombres accesibles a enlaces | Abierto en Demoblaze; EX-01 |

Los artefactos de Actions tienen retención limitada; conservar copias locales fuera del repositorio. No publicar credenciales ni archivos temporales. Vincular en el informe final las capturas y métricas con sus fuentes, entorno y fecha. Las evidencias de ejecuciones históricas no sustituyen la validación de los checks del commit final.

## 10. Criterios de cierre y entrega

- Revisar los cuatro documentos acordados: plan de pruebas, análisis de IA, README e informe PDF consolidado. Verificar las ocho partes, nueve tareas y nueve entregables oficiales mediante una matriz dentro del informe, sin auditoría separada.
- Confirmar la revisión humana de las respuestas, puntuaciones, recomendaciones y uso responsable de IA. EX-01 ya fue aceptada por el participante; no declarar aprobado QG-08.
- Comprobar disponibilidad de evidencias, resultados de los siete jobs en el último commit, seis checks Required, ausencia de conflictos y resolución de conversaciones del PR.
- No integrar si falla un check obligatorio, faltan evidencias requeridas, no se ha revisado la ejecución técnica de accesibilidad o queda pendiente una decisión de alcance.
- Realizar Merge únicamente con autorización del participante después de revisar la documentación y el PR final.

**Dictamen al cierre de la ejecución de pruebas:** siete jobs exitosos en el último resultado aportado, seis checks obligatorios, performance y seguridad aprobados dentro del alcance, accesibilidad evaluada con QG-08 rechazado e IA evaluada con ocho casos aprobados. El participante aprobó el PDF y confirmó EX-01 el 30 de noviembre de 2026 (Colombia). El PDF aprobado se conserva sin modificaciones como evidencia del estado previo a la confirmación; este plan registra la decisión posterior. Pendientes: revisión humana de la documentación Markdown, validación del PR final y autorización del Merge. No se autoriza todavía el Merge.
