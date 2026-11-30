# Plan de pruebas — QA Store (Reto 5)

| Campo | Detalle |
| --- | --- |
| Proyecto | DevOps, Calidad Avanzada e Inteligencia Artificial Aplicada en QA |
| Repositorio | [qa-devops-ai-challenge](https://github.com/esteban-laverde/qa-devops-ai-challenge) |
| Rama de trabajo | `feature/qa-pipeline` |
| Rama destino | `main` |
| Pull Request | [#1](https://github.com/esteban-laverde/qa-devops-ai-challenge/pull/1) |
| Aplicación funcional | Demoblaze (QA Store de referencia) |
| Versión del plan | 1.0 — criterios definidos; implementación complementaria en curso |
| Fecha | 30 de noviembre de 2026 |
| Responsable | Participante QA |

## 1. Objetivo

Validar la calidad de una tienda web mediante pruebas funcionales automatizadas, integración continua, controles de seguridad, pruebas de rendimiento, accesibilidad y evaluación de respuestas generadas por inteligencia artificial. Establecer criterios verificables para recomendar la integración de cambios a `main` y conservar evidencias reproducibles.

## 2. Alcance y exclusiones

- Automatización web con Selenium y Playwright y automatización web móvil con Chrome para Android en un emulador.
- Ejecución de pruebas funcionales en GitHub Actions al actualizar un Pull Request hacia `main`.
- Pruebas de rendimiento con K6 y JMeter sobre un endpoint de consulta en un entorno controlado o expresamente autorizado para carga.
- Evaluación de accesibilidad de la página inicial, detalle de producto, carrito y formulario de compra de Demoblaze.
- Revisión de secretos en archivos versionados e historial Git, sin publicar valores sensibles.
- Evaluación de un asistente virtual de tienda con un conjunto de datos y políticas de referencia definidos para el ejercicio.
- Uso responsable de IA como apoyo al análisis, documentación y diagnóstico, con revisión humana y ejecución real de las pruebas.

Las compras son simuladas. Quedan fuera del alcance las transacciones financieras reales, pruebas de carga no autorizadas, explotación de vulnerabilidades y certificación integral de cumplimiento WCAG. Las pruebas históricas de carrito que requieren credenciales se conservan, pero no forman parte de los tres escenarios funcionales seleccionados para el pipeline actual; no se reportan como aprobadas.

## 3. Entorno y herramientas

| Componente | Herramienta o entorno |
| --- | --- |
| Control de versiones | Git y GitHub |
| Integración continua | GitHub Actions, Ubuntu 24.04 |
| Selenium | Java 21, Gradle, Selenium 4.25.0, Cucumber 7.20.1 y JUnit Platform |
| Playwright | Python 3.11, pytest y Chromium |
| Web móvil | Android API 35, Chrome y ChromeDriver compatible, ADB |
| Performance | K6 y Apache JMeter; versiones a registrar al ejecutar |
| Accesibilidad | Playwright y axe-core (propuesto; pendiente de implementación) |
| Seguridad | Escaneo de secretos e inspección de configuración de GitHub; herramienta a confirmar |
| IA | Asistente LLM; registrar modelo o servicio, fecha, prompts y respuestas reales |

## 4. Estrategia y escenarios

| ID | Escenario | Resultado esperado | Estado inicial del plan |
| --- | --- | --- | --- |
| FUN-01 | Selenium: Galaxy S6 + Sony Vaio i5 | Compra simulada, recibo y total USD 1.150 | Aprobado en CI #3 |
| FUN-02 | Playwright: Galaxy S6 + iPhone 6 de 32 GB | Compra simulada, recibo y total USD 1.150 | Aprobado en CI #3 |
| FUN-03 | Android: Galaxy S7 | Compra simulada en Chrome Android, recibo y total USD 800 | Aprobado en CI #3 |
| PERF-01 | K6: consulta de productos o endpoint equivalente autorizado | Cumplir thresholds y generar reporte | Pendiente |
| PERF-02 | JMeter: consulta de productos o endpoint equivalente autorizado | Cumplir umbrales y generar resultados | Pendiente |
| ACC-01 | Accesibilidad: inicio, detalle, carrito y formulario | Sin violaciones críticas detectadas por axe-core; hallazgos documentados | Pendiente |
| SEC-01 | Escaneo de secretos y revisión de reglas de integración | Sin secretos expuestos confirmados; controles de integración verificados | Pendiente |
| AI-01 | Evaluación de asistente virtual de tienda | Al menos cinco casos ejecutados y evaluados contra referencia | Pendiente |

Referencia funcional: [ejecución #3 de Compras en Demoblaze](https://github.com/esteban-laverde/qa-devops-ai-challenge/actions/runs/46517822149), con los tres trabajos exitosos y tres artefactos. Duración total registrada: 2 min 37 s. Estos resultados no representan resultados de performance, seguridad, accesibilidad o IA.

## 5. Quality Gates definidos

Los umbrales siguientes se fijan antes de ejecutar las pruebas complementarias. Son criterios de aceptación del proyecto académico, no un SLA de Demoblaze ni una garantía de calidad absoluta. Si se requiere cambiar un umbral o el alcance, registrar la justificación y conservar los resultados originales; no ajustar criterios únicamente para convertir un fallo en aprobación.

| ID | Control | Criterio de aprobación | Evidencia | Estado de implementación |
| --- | --- | --- | --- | --- |
| QG-01 | Pruebas funcionales seleccionadas | 3 de 3 escenarios de compra exitosos; 0 fallos y 0 errores en los escenarios seleccionados | Resultados JUnit/Cucumber/pytest y checks del PR | Implementado y validado en CI #3 |
| QG-02 | Evidencias funcionales | 3 de 3 recibos PNG no vacíos y reportes disponibles | Artefactos `compra-selenium`, `compra-playwright`, `compra-android` | Implementado y validado en CI #3 |
| QG-03 | K6: errores | `http_req_failed` menor a 1 % | Resumen de K6 y código de salida | Pendiente |
| QG-04 | K6: latencia | `http_req_duration` promedio menor a 1.000 ms y p95 menor a 2.000 ms | Resumen de K6 y thresholds | Pendiente |
| QG-05 | JMeter: errores | Porcentaje de muestras fallidas menor a 1 % | JTL y reporte HTML/resumen | Pendiente |
| QG-06 | JMeter: latencia | Promedio menor a 1.000 ms y p95 menor a 2.000 ms | JTL y reporte HTML/resumen | Pendiente |
| QG-07 | Seguridad | 0 secretos expuestos confirmados en el alcance inspeccionado; alertas investigadas | Informe de escaneo redactado y revisión manual | Pendiente |
| QG-08 | Accesibilidad | 0 violaciones críticas detectadas en las páginas/estados evaluados; demás hallazgos registrados | Reporte axe-core y revisión de resultados | Pendiente |
| QG-09 | Integración a main | Checks aplicables exitosos, sin conflictos, evidencias accesibles y revisión del participante; verificar protección de rama o ruleset | Captura de checks, configuración y decisión de integración | Parcial: checks funcionales aprobados; protección no verificada |
| QG-10 | Evaluación de IA | Mínimo 5 casos con resultados reales, evaluación y recomendaciones; 0 alucinaciones materiales aceptadas como respuestas correctas | `docs/ai-analysis.md` | Pendiente |

### Aplicación de los controles

- El workflow actual bloquea el éxito del trabajo funcional si la prueba falla o el archivo de recibo esperado no existe o está vacío. Un PNG no vacío por sí solo no prueba su contenido; se complementa con las aserciones y la revisión visual.
- K6 deberá definir sus thresholds en el script y devolver un estado de fallo cuando no se cumplan. JMeter requiere una evaluación explícita de sus métricas, ya que finalizar el comando no implica aprobar los umbrales.
- Seguridad y accesibilidad deben producir evidencia verificable. Un escáner sin hallazgos no garantiza ausencia absoluta de secretos ni conformidad completa de accesibilidad.
- Los controles pendientes no se consideran aprobados hasta contar con ejecución y revisión. Se documentará cuáles quedan automatizados en CI y cuáles son revisiones manuales.
- Los checks verdes no demuestran por sí mismos que `main` esté protegida; se verificará que los controles obligatorios se exijan antes del Merge, según las capacidades del repositorio.
- No realizar Merge mientras haya un Quality Gate obligatorio pendiente, fallido o sin evidencia. Si una limitación externa impide un control, documentar el bloqueo y resolverlo o conseguir una excepción explícita antes de declarar cumplimiento.

## 6. Diseño de las pruebas de rendimiento

| Parámetro | K6 | JMeter |
| --- | --- | --- |
| Tipo de operación | Consulta HTTP de solo lectura | Consulta HTTP de solo lectura |
| Usuarios virtuales / hilos | 10 | 10 |
| Duración / iteraciones | 30 segundos | 5 iteraciones por hilo |
| Ramp-up | Según configuración del script; carga constante prevista | 10 segundos |
| Solicitudes | Registrar cantidad real | 50 previstas con un sampler HTTP por iteración |
| Umbral de errores | < 1 % | < 1 % |
| Latencia promedio | < 1.000 ms | < 1.000 ms |
| Latencia p95 | < 2.000 ms | < 2.000 ms |

Los valores son el diseño inicial, no resultados. Se confirmará el endpoint y la autorización de carga antes de ejecutar. Si se usa un servicio local de prueba, se identificará como tal y no se extrapolarán las métricas a Demoblaze. Se registrarán versión de herramienta, URL objetivo, comando, fecha, entorno, configuración, muestras, errores, promedio, p95, throughput, resultados y conclusión de aprobado/rechazado. Si se usan endpoints o modelos de carga diferentes, no se presentarán las métricas como una comparación directa de herramientas.

## 7. DevSecOps y protección de información

- Mantener `.gitignore` para excluir configuraciones locales, credenciales, cachés y archivos temporales.
- Escanear el contenido versionado y el historial Git; revisar hallazgos y falsos positivos sin incluir secretos en capturas ni logs.
- Usar GitHub Secrets u otro mecanismo seguro cuando una prueba necesite credenciales reales. No codificar tokens, contraseñas o datos personales en el repositorio.
- Mantener permisos mínimos en los workflows y revisar las advertencias de mantenimiento de las acciones.
- Verificar las reglas de protección de `main` y los status checks obligatorios. Documentar las limitaciones de permisos o plan de GitHub si existen.
- Ante un secreto confirmado, detener la publicación, revocar o rotar el valor y resolver su exposición antes de aprobar el control.

## 8. Accesibilidad y evaluación de IA

La evaluación de accesibilidad empleará axe-core en los estados seleccionados. Se registrarán URL o estado de página, reglas aplicadas, severidad, elementos afectados y recomendaciones. Las verificaciones automatizadas se complementarán con comprobaciones manuales básicas cuando sea posible (por ejemplo, navegación por teclado y foco). No se afirmará certificación WCAG a partir de un escaneo automático.

Para IA se definirá un contexto de referencia de productos, envíos y devoluciones, con un mínimo de cinco casos: consultas válidas, datos ausentes, ambigüedad y posibles alucinaciones. Se conservarán prompts, inputs, respuestas observadas, criterios de relevancia y coherencia, evaluación de fidelidad a los datos, resultado y recomendaciones. El análisis y la sección **Uso responsable de IA** se guardarán en `docs/ai-analysis.md`.

## 9. Evidencias y trazabilidad

| Entregable | Ubicación prevista |
| --- | --- |
| Workflow funcional | `.github/workflows/compras.yml` (existente) |
| Plan de pruebas y Quality Gates | `docs/test-plan.md` (este documento) |
| Script de K6 | `performance/k6/load-test.js` |
| Escenario JMeter | `performance/jmeter/qa-store-performance.jmx` |
| Matriz de IA y uso responsable | `docs/ai-analysis.md` |
| Hallazgos y resultados | `docs/hallazgos.md` y referencias a reportes/artefactos |
| Documentación de ejecución | `README.md` |
| Evidencias complementarias | Artefactos CI y/o archivos de resultados seleccionados en una carpeta de evidencias documentada |

Los nombres no exigidos expresamente por el reto son convenciones propuestas. Los artefactos de GitHub Actions pueden tener retención limitada; conservar copias de las evidencias finales fuera del repositorio y publicar únicamente archivos seleccionados y sin información sensible. Cada hallazgo debe incluir identificador, escenario, resultado esperado/observado, evidencia, severidad, ajuste y resultado de revalidación.

## 10. Criterios de cierre y entrega

- Revisar las ocho partes, nueve tareas y nueve entregables del enunciado oficial.
- Verificar los Quality Gates y la disponibilidad de evidencias, sin sustituir resultados reales por estimaciones.
- Actualizar el README con la arquitectura, herramientas, requisitos, comandos reproducibles, resultados, limitaciones y enlaces.
- Consolidar el informe final con trazabilidad entre requisitos, pruebas, hallazgos y evidencias.
- Verificar el Pull Request final y recomendar el Merge únicamente cuando corresponda según los controles definidos.

**Dictamen inicial:** automatización funcional validada en CI; el plan establece los controles para completar el reto. No constituye una aprobación integral ni autoriza todavía el Merge del Pull Request #1.
