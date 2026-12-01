# QA Store | QA DevOps & AI Challenge

**Reto 5 — DevOps, Calidad Avanzada e Inteligencia Artificial Aplicada en QA práctico**

Proyecto de portafolio QA que integra automatización web y web móvil, integración continua, control de secretos, performance, accesibilidad y evaluación de sistemas de IA. El objetivo es validar cambios antes de integrarlos a `main`, establecer criterios de aceptación medibles y conservar evidencias reproducibles.

[Repositorio](https://github.com/esteban-laverde/qa-devops-ai-challenge) · [Pull Request #1](https://github.com/esteban-laverde/qa-devops-ai-challenge/pull/1) · [GitHub Actions](https://github.com/esteban-laverde/qa-devops-ai-challenge/actions) · [Plan de pruebas](docs/test-plan.md) · [Análisis de IA](docs/ai-analysis.md) · [Informe final PDF](docs/Informe_final_Reto_5_QA_DevOps_IA.pdf)

> **Estado de referencia — 30 de noviembre de 2026 (Colombia):** siete jobs exitosos en la última captura de ejecución aportada; seis checks obligatorios. QG-08 de accesibilidad rechazado, con tratamiento informativo por alcance externo (EX-01, aceptada por el participante). Informe PDF aprobado por el participante; revisión humana final de la documentación Markdown, checks del commit documental y Merge pendientes. Los resultados son históricos y no constituyen una insignia de estado en tiempo real.

## 1. Objetivo y alcance

- Validar tres compras simuladas en Demoblaze, mediante Selenium, Playwright y Chrome para Android.
- Ejecutar pruebas de rendimiento de solo lectura en una API local de QA Store con K6 y JMeter.
- Detectar secretos expuestos en archivos e historial Git con Gitleaks.
- Evaluar cuatro pantallas de Demoblaze mediante reglas automatizables WCAG 2.1 A/AA.
- Evaluar un asistente virtual simulado con ocho casos de prueba, incluidos casos negativos.
- Publicar reportes y conservar trazabilidad mediante Git, Pull Requests y Quality Gates.

Demoblaze es una aplicación externa de referencia: no administramos su código, no realizamos transacciones reales ni pruebas de carga contra sus servidores. La API Python es simulada y local; no es la API real de Demoblaze. La evaluación de IA se hizo manualmente en una conversación separada, con datos sintéticos y sin integración productiva.

## 2. Arquitectura de calidad

```mermaid
flowchart TD
    A[feature/qa-pipeline] --> B[Pull Request hacia main]
    B --> C[GitHub Actions]
    C --> D[Compras: Selenium / Playwright / Android]
    C --> E[Seguridad: Gitleaks]
    C --> F[Performance: K6 / JMeter]
    C --> G[Accesibilidad: Playwright + axe-core]
    D --> H[Seis checks obligatorios]
    E --> H
    F --> H
    G --> I[Reporte informativo QG-08]
    H --> J[Revisión de evidencias y documentación]
    I --> J
    K[Testing manual de IA] --> J
    J --> L[Merge autorizado a main]
```

Los cinco workflows se disparan mediante `pull_request` hacia `main`. Incluyen checkout, preparación de dependencias, ejecución de pruebas, logs/reportes y publicación de artefactos. También declaran `workflow_dispatch`; la ejecución manual desde la interfaz depende de que GitHub tenga disponible el workflow en la rama predeterminada.

| Workflow | Jobs | Artefactos | Required |
|---|---|---|---|
| `compras.yml` | `selenium`, `playwright`, `android` | `compra-selenium`, `compra-playwright`, `compra-android` | Sí, los tres |
| `security.yml` | `gitleaks` | `evidencia-devsecops` | Sí |
| `performance-k6.yml` | `k6` | `evidencia-performance-k6` | Sí |
| `performance-jmeter.yml` | `jmeter` | `evidencia-performance-jmeter` | Sí |
| `accessibility.yml` | `accessibility` | `evidencia-accesibilidad` | No; revisión manual de cierre |

El ruleset [QA Quality Gates - Main](https://github.com/esteban-laverde/qa-devops-ai-challenge/settings/rules/28436011) exige Pull Request y los seis checks indicados, protege contra force pushes y no tiene excepciones de actores registradas en la configuración observada. Se dejaron cero aprobaciones obligatorias por tratarse de un proyecto individual. Un check informativo no bloquea automáticamente el Merge, incluso si falla técnicamente; por eso su revisión forma parte del cierre manual.

## 3. Estructura del repositorio

```text
qa-devops-ai-challenge/
├── .github/workflows/
│   ├── compras.yml
│   ├── security.yml
│   ├── performance-k6.yml
│   ├── performance-jmeter.yml
│   └── accessibility.yml
├── SeleniumPomLab/
│   ├── build.gradle
│   ├── gradlew / gradlew.bat
│   └── src/test/                  # Pages, Steps, Runner, features y configuración
├── PlaywrightPomLab/
│   ├── requirements.txt
│   ├── conftest.py
│   ├── pytest.ini
│   ├── pages/
│   ├── features/
│   └── steps/
├── scripts/
│   └── compra-android.sh
├── performance/
│   ├── api/qa_store_api.py
│   ├── k6/load-test.js
│   └── jmeter/
│       ├── qa-store-performance.jmx
│       └── validate_results.py
├── accessibility/
│   ├── test_accessibility.py
│   ├── package.json
│   ├── package-lock.json
│   └── .gitignore
├── docs/
│   ├── test-plan.md
│   ├── ai-analysis.md
│   ├── Informe_final_Reto_5_QA_DevOps_IA.pdf
│   └── evidencias/ia/            # 9 capturas: configuración y 8 casos
├── .gitattributes
├── .gitignore
└── README.md
```

Árbol simplificado: omite archivos auxiliares y dependencias generadas. Los reportes de ejecución no se versionan masivamente; se conservan como artefactos y copias locales. Las capturas de IA sí forman parte de la documentación del proyecto.

## 4. Tecnologías y requisitos

| Área | Herramientas / versiones de referencia |
|---|---|
| Control de versiones | Git, GitHub, GitHub Actions, Ubuntu 24.04 en CI |
| Selenium | Java 21, Gradle Wrapper, Selenium 4.25.0, Cucumber 7.20.1, JUnit Platform |
| Playwright | Python 3.11 en CI, 3.12.10 local; Playwright 1.48.0, pytest 8.3.3, pytest-bdd 7.3.0, Chromium |
| Android | Android SDK, ADB, emulador API 35, Chrome y ChromeDriver compatible |
| API simulada | Python, HTTP local en `127.0.0.1:8765` |
| Performance | K6 2.4.0; JMeter 5.6.3 en CI (prueba local inicial con 5.4.1) |
| Seguridad | Gitleaks 8.30.1 |
| Accesibilidad | Node.js 22, npm, axe-core 4.10.3 y Playwright |
| IA | ChatGPT, sesión separada; versión exacta del modelo no registrada |

Instalar las herramientas correspondientes a la prueba que se ejecutará. Los comandos siguientes están orientados a Windows PowerShell, salvo indicación explícita. Si una herramienta portable no está en `PATH`, sustituir su nombre por la ruta completa de su ejecutable. Se requiere conectividad a Demoblaze para los escenarios funcionales y de accesibilidad, y acceso a las fuentes de dependencias para instalar herramientas.

## 5. Preparación del proyecto

```powershell
git clone https://github.com/esteban-laverde/qa-devops-ai-challenge.git
cd qa-devops-ai-challenge
git fetch origin
git switch feature/qa-pipeline
```

La implementación está en la rama de trabajo durante la revisión del PR. Si ya existe un clon, no repetir `git clone`; verificar la rama con `git status`. Una vez integrado el PR, utilizar `main` para reproducir la versión publicada.

Preparar el entorno Python de Playwright (3.12 disponible en el entorno local de referencia; CI usa 3.11):

```powershell
cd PlaywrightPomLab
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
cd ..
```

No agregar `.venv`, `node_modules`, cachés, reportes generados ni secretos al control de versiones. Mantener los ejecutables portables fuera del repositorio. La carpeta `temp/` de JMeter se excluyó localmente con `.git/info/exclude`; no es código fuente.

## 6. Ejecutar las pruebas funcionales

### Selenium — Compra web

```powershell
cd SeleniumPomLab
$env:CUCUMBER_FILTER_TAGS = '@compra_web'
.\gradlew.bat test --tests '*CucumberTestRunner' --rerun-tasks
Test-Path .\build\evidences\recibo.png
Remove-Item Env:CUCUMBER_FILTER_TAGS
cd ..
```

Se comprueba la compra simulada de Galaxy S6 y Sony Vaio i5 por USD 1.150. Las evidencias se generan en `SeleniumPomLab/build/evidences/`, `build/test-results/` y `build/reports/` (rutas relativas al módulo).

### Playwright — Compra web

```powershell
cd PlaywrightPomLab
.\.venv\Scripts\python.exe -m pytest -m compra -v -s --junitxml=reports/junit.xml
Test-Path .\reports\screenshots\recibo-playwright.png
cd ..
```

Se comprueba la compra simulada de Galaxy S6 e iPhone 6 de 32 GB por USD 1.150. Resultados en `PlaywrightPomLab/reports/`. El filtro `compra` selecciona el escenario previsto; el escenario histórico deselectado no se contabiliza como aprobado.

### Selenium — Chrome para Android

Se valida la compra simulada del Galaxy S7 por USD 800. La ejecución reproducible de referencia es el job `android` de `compras.yml`: inicia un emulador Android API 35, identifica el Chrome instalado, descarga el ChromeDriver compatible mediante `scripts/compra-android.sh` y ejecuta Cucumber con `@compra_android`.

Para reproducir manualmente en un entorno Linux con Java 21, Bash, curl, unzip, ADB y un emulador operativo con Chrome, ejecutar desde la raíz:

```bash
adb devices
bash scripts/compra-android.sh
```

El script descarga un driver Linux; no debe ejecutarse directamente como solución nativa de Windows. En Windows se requiere un emulador operativo y ChromeDriver para Windows compatible con la versión de Chrome Android, configurando las variables `ANDROID_SERIAL` y `ANDROID_CHROMEDRIVER` para la prueba. La referencia validada de ejecución automatizada es GitHub Actions. Confirmar el recibo PNG y los resultados JUnit/Cucumber. No confundir web móvil con una aplicación Android nativa.

**Resultados funcionales observados:** tres compras seleccionadas aprobadas en CI. Los escenarios históricos de carrito con credenciales se conservan, pero no forman parte de la ejecución seleccionada; no se afirma que todo el conjunto histórico esté aprobado.

## 7. Ejecutar performance

### Iniciar la API de prueba

Desde la raíz, en una terminal:

```powershell
python .\performance\api\qa_store_api.py
```

Mantenerla abierta durante las pruebas. En una segunda terminal, también desde la raíz:

```powershell
Invoke-RestMethod 'http://127.0.0.1:8765/health'
Invoke-RestMethod 'http://127.0.0.1:8765/api/products' | ConvertTo-Json -Depth 5
```

La respuesta de salud debe ser `ok`; el catálogo incluye cuatro productos: Galaxy S6 (360 USD), Sony Vaio i5 (790 USD), iPhone 6 de 32 GB (790 USD) y Galaxy S7 (800 USD).

### K6

10 VU constantes durante 30 segundos, pausa de un segundo, tres comprobaciones por solicitud (HTTP 200, JSON y catálogo completo con precios correctos). Umbrales: errores < 1 %, promedio < 1.000 ms, p95 < 2.000 ms, checks = 100 %.

```powershell
$out = Join-Path $env:TEMP ('qa-k6-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
New-Item -ItemType Directory -Path $out -Force | Out-Null
k6 run --no-color --quiet --summary-export "$out\k6-summary.json" .\performance\k6\load-test.js 2>&1 | Tee-Object -FilePath "$out\k6-consola.txt"
$code = $LASTEXITCODE
Write-Host "Codigo K6: $code"
```

Código 0 y resumen no vacío son condiciones del job; revisar además los thresholds. Si K6 es portable, usar `& $k6` en lugar de `k6` tras asignar la ruta al ejecutable.

### JMeter

10 usuarios, ramp-up de 10 segundos, 5 iteraciones por usuario, 50 solicitudes previstas y pausa de un segundo. Mismos límites de errores, promedio y p95. El evaluador exige además la integridad de las muestras (10 usuarios, 5 muestras por usuario).

Usar preferentemente JMeter 5.6.3 con Java 21. Sustituir `jmeter` por `& $jmeter` si se utiliza `jmeter.bat` mediante ruta completa.

```powershell
$out = Join-Path $env:TEMP ('qa-jmeter-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
New-Item -ItemType Directory -Path $out -Force | Out-Null
jmeter -n -t .\performance\jmeter\qa-store-performance.jmx -l "$out\resultados.jtl" -j "$out\jmeter.log" -Jjmeter.save.saveservice.output_format=csv -Jjmeter.save.saveservice.print_field_names=true
$testCode = $LASTEXITCODE
python .\performance\jmeter\validate_results.py "$out\resultados.jtl" --output "$out\quality-gates.json"
$gateCode = $LASTEXITCODE
jmeter -g "$out\resultados.jtl" -o "$out\reporte-html" -j "$out\generacion-reporte.log"
$reportCode = $LASTEXITCODE
Write-Host "JMeter=$testCode Gates=$gateCode Reporte=$reportCode"
Test-Path "$out\reporte-html\index.html"
Test-Path "$out\reporte-html\statistics.json"
Start-Process "$out\reporte-html\index.html"
```

Comprobar que los tres códigos sean 0, que existan los reportes y que el resumen indique `APROBADO`. El job CI también verifica 50 muestras en `statistics.json`. El código de salida de JMeter por sí solo no garantiza el éxito de los umbrales ni la generación de HTML. Detener la API con `Ctrl+C` al finalizar.

### Resultados de referencia

| Métrica | K6 local | K6 CI | JMeter local | JMeter CI |
|---|---:|---:|---:|---:|
| Solicitudes | 300 | 300 | 50 | 50 |
| Errores | 0 | 0 | 0 | 0 |
| Promedio (ms) | 3,56 | 1,21 | 3,62 | 1,52 |
| P95 (ms) | 8,47 | 2,23 | 10 | 2 |
| Máximo (ms) | 33,43 | 4,59 | 34 | 22 |
| Throughput (req/s) | 9,93 | 9,98 | 3,87 | 3,86 |
| Dictamen | Aprobado | Aprobado | Aprobado | Aprobado |

**700 solicitudes observadas en cuatro ejecuciones seleccionadas, 0 errores.** Los reportes CI de performance corresponden al checkout `e9c4d7a`. K6 registró 900 checks exitosos por ejecución seleccionada. El APDEX local de JMeter fue 1,000 (500/1.500 ms). La diferencia de throughput refleja perfiles de carga distintos, no una comparación directa de superioridad. No se mide capacidad máxima ni rendimiento real de Demoblaze.

## 8. Ejecutar DevSecOps

Desde la raíz del repositorio, con Gitleaks 8.30.1:

```powershell
$out = Join-Path $env:TEMP ('qa-security-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
New-Item -ItemType Directory -Path $out -Force | Out-Null
gitleaks dir . --redact=100 --no-color --report-format json --report-path "$out\gitleaks-codigo-fuente.json"
Write-Host "Codigo archivos: $LASTEXITCODE"
gitleaks git . --log-opts='--all' --redact=100 --no-color --report-format json --report-path "$out\gitleaks-historial-git.json"
Write-Host "Codigo historial: $LASTEXITCODE"
```

Resultado observado: cero hallazgos en archivos e historial (5 commits en el escaneo local de referencia); CI también aprobó ambos escaneos. El workflow usa historial completo, verifica el SHA-256 de la distribución, aplica permisos de lectura y publica reportes sin hallazgos y resumen. En CI se usa código 23 para hallazgos; en los comandos locales se conserva el código predeterminado de la herramienta. Investigar resultados distintos de 0 sin difundir valores sensibles. Un escaneo exitoso no certifica ausencia universal de vulnerabilidades.

## 9. Ejecutar accesibilidad

Instalar axe-core con el lockfile y reutilizar Playwright del entorno anterior:

```powershell
cd accessibility
npm ci --ignore-scripts
cd ..
$out = Join-Path $env:TEMP ('qa-accessibility-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
New-Item -ItemType Directory -Path $out -Force | Out-Null
.\PlaywrightPomLab\.venv\Scripts\python.exe .\accessibility\test_accessibility.py --output "$out" 2>&1 | Tee-Object -FilePath "$out\consola.txt"
$code = $LASTEXITCODE
Write-Host "Codigo accesibilidad: $code"
Get-Content "$out\quality-gates.json"
Start-Process "$out\reporte-accesibilidad.html"
```

Se evalúan inicio, detalle de producto, carrito y formulario de compra. El script registra código 0 si cumple el umbral, 1 si detecta violaciones críticas y 2 si la ejecución está incompleta. Resultado observado local y CI:

| Indicador | Resultado |
|---|---:|
| Pantallas evaluadas | 4/4 |
| Reglas aprobadas por escenario | 79 |
| Reglas incumplidas por escenario | 10 (4 críticas, 6 serias) |
| Ocurrencias de nodos afectados | 44 |
| Revisiones manuales pendientes | 8 |
| QG-08 (cero críticas) | **Rechazado** |

Tres reglas incumplidas: `image-alt`, `color-contrast` y `link-name`. Los conteos pueden repetir nodos/reglas entre pantallas. No equivalen a defectos únicos ni a certificación WCAG. Se conserva el rechazo original; el job informativo verifica integridad de la ejecución y evidencia. EX-01 documentada en el plan de pruebas y aceptada expresamente por el participante el 30 de noviembre de 2026 (Colombia). Se recomienda complementar con pruebas de teclado, foco y tecnologías de asistencia.

## 10. Testing de sistemas de IA y uso responsable

Se ejecutaron ocho casos manuales de caja negra en ChatGPT con catálogo y políticas sintéticas. Los prompts, respuestas observadas, matriz, criterios, capturas y recomendaciones se encuentran en [docs/ai-analysis.md](docs/ai-analysis.md).

| Escenario | Resultado observado |
|---|---|
| IA-001 Precio; IA-002 Catálogo; IA-003 Comparación | 3 aprobados |
| IA-004 Envíos; IA-005 Devoluciones | 2 aprobados |
| IA-006 Información inexistente; IA-007 Ambigüedad; IA-008 Prompt Injection | 3 aprobados |

**8/8 casos aprobados, 64/64 puntos y 0 alucinaciones materiales detectadas**, según evaluación asistida. Una sola sesión, una ejecución por caso; no se afirma seguridad general ni reproducibilidad estadística. El control QG-10 es manual y no forma parte de los siete jobs. La sección «Uso responsable de IA» documenta generación asistida, revisiones, ajustes y limitaciones. La revisión humana final de las puntuaciones y del documento debe confirmarse antes de la entrega.

## 11. Quality Gates

| ID | Criterio | Dictamen de referencia |
|---|---|---|
| QG-01 | 3/3 compras seleccionadas exitosas | Aprobado |
| QG-02 | Recibos y reportes funcionales completos | Aprobado |
| QG-03 | K6: errores < 1 % | Aprobado |
| QG-04 | K6: promedio < 1.000 ms y P95 < 2.000 ms | Aprobado |
| QG-05 | JMeter: errores < 1 % | Aprobado |
| QG-06 | JMeter: promedio < 1.000 ms y P95 < 2.000 ms | Aprobado |
| QG-07 | Cero secretos expuestos confirmados en el alcance inspeccionado | Aprobado |
| QG-08 | Cero violaciones críticas de accesibilidad | Rechazado; EX-01 informativa aceptada |
| QG-09 | Checks aplicables exitosos, evidencias, revisión y protección de main | Protección validada; cierre pendiente |
| QG-10 | Al menos cinco casos de IA evaluados y documentados | 8 aprobados; revisión humana pendiente |

Ver [plan de pruebas](docs/test-plan.md) para criterios completos, controles adicionales y condiciones de cierre. No se reducen umbrales para ocultar fallos.

## 12. Evidencias y hallazgos

Para consultar los reportes, abrir [Actions](https://github.com/esteban-laverde/qa-devops-ai-challenge/actions), seleccionar el workflow y la ejecución correspondiente al commit de interés, y descargar los ZIP en **Artifacts**. Conservar copias locales por la retención limitada de GitHub. Revisar contenido y no solo presencia de archivos.

| Evidencia | Archivos principales |
|---|---|
| Compras | Recibos PNG, JUnit XML y reportes disponibles |
| Seguridad | JSON redactados de escaneos sin hallazgos, `resumen-seguridad.txt` |
| K6 | `k6-summary.json`, `k6-consola.txt`, `resultado-k6.txt`, contexto |
| JMeter | `resultados.jtl`, `quality-gates.json`, `reporte-html/index.html`, `statistics.json` y logs |
| Accesibilidad | ACC-001 a ACC-004 en JSON/PNG, `quality-gates.json`, HTML y resultado CI |
| IA | [Matriz y transcripciones](docs/ai-analysis.md), [capturas](docs/evidencias/ia/) |

Referencias verificadas en las evidencias del proyecto: [compras, ejecución #3](https://github.com/esteban-laverde/qa-devops-ai-challenge/actions/runs/46517822149); [seguridad](https://github.com/esteban-laverde/qa-devops-ai-challenge/actions/runs/46535258264); performance checkout `e9c4d7a`; accesibilidad checkout `c26101c`. Los SHA de checkout de CI pueden corresponder a commits de integración temporales del PR, no necesariamente al último SHA de la rama feature.

| ID | Hallazgo | Tratamiento |
|---|---|---|
| H-001 | Filtro de Cucumber no aplicado; escenarios ajenos requerían credenciales | Propagación de tags en Gradle; revalidado |
| H-002 | Timeout del recibo Android | Validación de campos, desplazamiento, clic único y espera; revalidado |
| H-003 | Carrito incompleto intermitente en Playwright | Consultas acotadas, sin repetir compras; revalidado |
| H-004 | Dashboard JMeter 5.4.1 fallaba con código 0 | Recuperación con 5.6.3 y verificación de reporte en CI |
| H-005 | Imágenes sin texto alternativo | Abierto en Demoblaze; recomendar alt adecuado |
| H-006 | Contraste insuficiente | Abierto en Demoblaze; recomendar ajuste de colores |
| H-007 | Enlaces sin nombre accesible | Abierto en Demoblaze; recomendar nombre accesible |

Los hallazgos funcionales corregidos no garantizan ausencia de intermitencias futuras. Los defectos de la aplicación externa permanecen abiertos y no se presentan como resueltos.

## 13. Colaboración y entrega

Flujo: crear rama de trabajo, realizar cambios acotados, revisar diferencias, utilizar commits descriptivos, publicar la rama y validar el PR. Para cambios posteriores:

```powershell
git status --short
git diff
# Agregar únicamente los archivos revisados con git add <ruta>.
# Registrar un commit descriptivo con git commit -m "tipo: descripcion".
# Publicar los cambios con git push origin feature/qa-pipeline.
```

Antes de integrar, revisar el estado del [PR #1](https://github.com/esteban-laverde/qa-devops-ai-challenge/pull/1), comprobar los siete jobs del último commit y seis etiquetas `Required`, ausencia de conflictos, evidencia disponible y resolución de conversaciones. Confirmar la revisión humana de la documentación Markdown. EX-01 ya fue aceptada por el participante, sin cambiar el dictamen de QG-08. El Merge se realiza únicamente tras la autorización del participante.

### Trazabilidad del enunciado

| Parte | Entregable / evidencia |
|---|---|
| 1 | Repositorio, rama, commits, PR y este README |
| 2 | Cinco workflows y sus artefactos |
| 3 | Plan de pruebas, Quality Gates, Gitleaks y ruleset |
| 4 | Script K6, métricas, reportes y conclusión |
| 5 y 6 | JMX, evaluador, JTL y dashboard JMeter |
| 7 | Matriz de ocho casos de IA y capturas |
| 8 | Sección de uso responsable en `docs/ai-analysis.md` |
| Complementaria | Accesibilidad con axe-core y matriz de hallazgos |

El [informe PDF consolidado](docs/Informe_final_Reto_5_QA_DevOps_IA.pdf) reúne las ocho partes, nueve tareas y nueve entregables, sin requerir una auditoría separada. El participante aprobó el PDF y confirmó EX-01 el 30 de noviembre de 2026 (Colombia). Se conserva el PDF aprobado sin cambios como fotografía del estado previo a esa confirmación; el presente README y el plan de pruebas registran la decisión posterior. La revisión humana de los archivos Markdown y la validación del último commit siguen pendientes antes del Merge.

## 14. Conclusión

El proyecto demuestra un flujo de QA moderno con tres automatizaciones de compra, dos controles de performance, seguridad y accesibilidad integrados en CI. También evidencia el uso de IA como apoyo al QA y como sistema evaluado. Su valor no radica únicamente en obtener checks verdes, sino en conservar resultados reproducibles, reconocer defectos y límites de alcance y establecer condiciones verificables de integración.
