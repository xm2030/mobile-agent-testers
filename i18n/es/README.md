<div align="center">

<img src="../../assets/logo.svg" alt="" width="96" height="96">

# mobile-agent-testers

**20 testers con IA en 20 teléfonos distintos, en paralelo, en los runners gratuitos de GitHub.**

[![Tests](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml/badge.svg)](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/pierridotite/mobile-agent-testers?style=flat)](https://github.com/pierridotite/mobile-agent-testers/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](../../LICENSE)
![iOS + Android](https://img.shields.io/badge/platforms-iOS%20%2B%20Android-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange)
[![Paper](https://img.shields.io/badge/paper-Explore--Compile--Replay-18181B)](https://doi.org/10.5281/zenodo.24565285)

**[Ejemplos](docs/examples.md)** · **[Demo del dashboard](https://pierridotite.github.io/mobile-agent-testers/)** · **[Comparativa](../../docs/compare.md)** · **[Preguntas frecuentes](docs/faq.md)** · **[Personas](../../personas.json)** · **[Contribuir](../../CONTRIBUTING.md)**

<sub>[English](../../README.md) · [简体中文](../zh-CN/README.md) · [日本語](../ja/README.md) · Español · [Português](../pt-BR/README.md) · [Tiếng Việt](../vi/README.md) · [Türkçe](../tr/README.md) · [Deutsch](../de/README.md) · [हिन्दी](../hi/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [Русский](../ru/README.md) · [Bahasa Indonesia](../id/README.md) · [Italiano](../it/README.md) · [Svenska](../sv/README.md) · [Polski](../pl/README.md) · [Shqip](../sq/README.md)</sub>

<sub>Parte de los agent testers basados en ECR: **mobile-agent-testers** · [web-agent-testers](https://github.com/pierridotite/web-agent-testers) · [Explore-Compile-Replay](https://github.com/pierridotite/explore-compile-replay) · [página de inicio](https://pierridotite.github.io/explore-compile-replay/)</sub>

<a href="https://www.linkedin.com/in/pierre-raffalli/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/linkedin-follow-dark.svg"><img src="../../assets/linkedin-follow-light.svg" alt="Follow Pierre Raffalli on LinkedIn" width="250" height="40"></picture></a>
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a><br>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>

<sub>Traducción del README en inglés: puede ir con retraso, la referencia es [README.md](../../README.md).</sub>

</div>

<p align="center"><a href="../../assets/launch-video.mp4"><img src="../../assets/launch-video.gif" alt="Vídeo de lanzamiento, 26 segundos. Primero, grabaciones de pantalla reales de 20 testers con IA usando LocalSend a la vez: 10 emuladores de Android y 10 simuladores de iOS en 14 idiomas; cada teléfono muestra cuántos problemas reportó, 103 en total. Después, el mapa del dashboard con la app de demo: todas las pantallas, un carril de color por tester, un error que se convierte en test y un recorrido repetido sin modelo. Abre el vídeo con sonido." width="100%"></a><br>
<sub>Los teléfonos son grabaciones de pantalla reales de la ejecución en LocalSend; el mapa es el dashboard con la <a href="../../demo-app/">app de demo</a>. <a href="../../assets/launch-video.mp4">Vídeo con sonido (MP4)</a> · <a href="../../assets/localsend-20.mp4">Los 20 teléfonos, grabación completa</a> · <a href="../../docs/runs/localsend-20.md">La ejecución, dispositivo por dispositivo</a></sub></p>

**En resumen.** Sin scripts de prueba que escribir. Cada tester es un agente de Claude Code con su propio simulador de iOS
o emulador de Android en GitHub Actions. Interpreta una persona (iPhone SE en sueco con el texto más grande,
Pixel 7 al 200 %, iPad en alemán, árabe de derecha a izquierda...), usa tu app como un usuario nuevo (o recorre la función que le indiques) y escribe
un informe de errores con capturas. Flutter, React Native, Expo, Kotlin y Swift nativos, Kotlin
Multiplatform, Capacitor y .NET MAUI.

**Lo que no es.** No sustituye las pruebas E2E de pagos, inicio de sesión o integridad de datos: las ejecuciones de agentes no son deterministas y un hallazgo puede ser falso, así que mantenlas sin bloquear. No garantiza cobertura, no prueba el rendimiento ni la seguridad de tu app y no está libre de mantenimiento: los briefs y las trazas guardadas siguen a tu app. [docs/scope.md](../../docs/scope.md)

> [!TIP]
> **¿Pruebas un sitio web?** [web-agent-testers](https://github.com/pierridotite/web-agent-testers) lanza testers que interpretan personas en navegadores de escritorio y de teléfono desde Claude Code, y convierte cada recorrido en un test de Playwright.

## Inicio rápido

```bash
gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
cd my-testers && ./setup.sh           # par de claves + secrets + token de Claude (Windows: .\setup.ps1)
gh workflow run agent-testers.yml     # demo: 2 testers Android + 2 iOS, ~20 min
bash scripts/collect.sh <run id>      # descifra los informes y agrupa duplicados: runs/<id>/SUMMARY.md
```

Luego, en tu propia app:

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

O deja que Claude lo configure para tu app:

```
/plugin marketplace add pierridotite/mobile-agent-testers
/plugin install mobile-agent-testers@mobile-agent-testers
```

Todos los parámetros (compilación, briefs, reproducir un bug, modelos más baratos, argumentos de compilación, vídeo) y los frameworks compatibles: [docs/configuration.es.md](docs/configuration.md).

<details>
<summary>Lo que encuentra la ejecución de demo</summary>

La app de demo tiene [11 errores puestos a propósito](../../demo-app/BUGS.md). En [una ejecución](../../docs/runs/), los 4 testers de la demo encontraron 9 (de 2 a 7 minutos por agente, unos 21 minutos en total con las compilaciones), además de problemas reales que nadie había puesto (un botón bajo la barra de navegación de Android, datos que no se guardan al reiniciar). Uso del modelo: 0,87 $ para los 4.

</details>

## Coste, tiempo y límites

Medido en los 30 agentes Sonnet de las dos ejecuciones publicadas más grandes ([LocalSend](../../docs/runs/localsend-20.md), [AnkiDroid](../../docs/runs/ankidroid-10.md)), contando todos los agentes:

- **Uso del modelo por teléfono:** mediana 0,27 $, percentil 90 0,48 $, máximo 0,56 $. Desde los recortes de caché y herramientas de diciembre, los mismos agentes de LocalSend cuestan 0,14 $ cada uno ([página de costes](../../docs/runs/cost-2026-12.md)). Con una suscripción a Claude, cuenta en el uso de tu plan.
- **Tiempo de agente por teléfono:** mediana 4 minutos, percentil 90 8 minutos, más la compilación y el arranque de cada dispositivo. Los runners de GitHub son gratis para repos públicos; en un repo privado, los minutos de macOS cuentan diez veces.
- **Reglas de parada:** como mucho 400 turnos por agente, 120 minutos por job, y los hosts de `block_hosts` bloqueados dentro del teléfono.
- **Ejecuciones repetidas:** las mismas 10 personas, lanzadas dos veces, costaron 2,19 $ y 2,08 $; los caminos guardados, reproducidos en una build sin cambios, dieron lo que habían grabado 137 veces de 140; informes que venían de la configuración de la prueba y no de la app: 4 de 103 en LocalSend, 17 de 83 en AnkiDroid. Si dos ejecuciones encuentran los mismos errores todavía no está medido. Cada número con su ejecución: [el registro de fiabilidad](../../docs/reliability.md) (en inglés).

Lo que más falla, y cómo aparece cada caso en la página de la ejecución en vez de pasar en silencio: [docs/failure-modes.md](../../docs/failure-modes.md). Reproducir el recorrido de un agente es experimental: 4 de 10 se reprodujeron a la primera en LocalSend y 0 de 10 en AnkiDroid, donde los detiene una pantalla que solo sale en el primer arranque.

## Seguridad y datos

La app bajo prueba se trata como no fiable. Cada agente solo puede usar las herramientas de su brief (`adb` en su propio emulador desechable, un script de capturas, un script de escritura) y escribir en `results/`. Los informes, capturas y trazas se cifran en el runner con tu clave pública; el log público solo muestra recuentos y estados. No hay servidor y no se añade nada a tu app. Componentes y fronteras de confianza: [docs/architecture.md](../../docs/architecture.md). Para informar de una vulnerabilidad: [SECURITY.md](../../SECURITY.md).

La herramienta se prueba a sí misma: 421 pruebas sin conexión en Python 3.9 y 3.13 en cada push, unas 90 sobre estas fronteras (enlaces simbólicos y `..` en archivos, entidades XML, secretos fuera de la línea de comandos, las herramientas permitidas a los agentes). [docs/self-tests.md](../../docs/self-tests.md)

## Adoptarla

1. **En la sombra:** lánzala a mano o programada sobre una build de release, fuera de tu pipeline. Lee los informes y decide si valen lo que cuestan.
2. **Triaje:** quédate con las personas que encontraron problemas reales, escribe un brief para tus funciones clave y convierte los hallazgos confirmados en issues ([scripts/draft_issues.py](../../scripts/draft_issues.py)).
3. **Compilar y reproducir** (Android, experimental): un bug que valga la pena se convierte en un flujo de [Maestro](https://maestro.dev) que se reproduce sin modelo ([docs/replay.md](../../docs/replay.md)).

Versiones soportadas (Python, niveles de API del emulador, iOS, Xcode, Maestro, Playwright, Claude Code) y cómo actualizar: [docs/support.md](../../docs/support.md). Para quitarla, borra el repo y sus secretos; los informes, hallazgos y flujos compilados siguen siendo legibles sin ella ([coste de salida](../../docs/support.md#exit-cost)).

## Qué puede hacer

Cada persona explora tu app como un usuario nuevo y cuenta qué le impide avanzar, con capturas numeradas. Una ejecución también puede recorrer una función de principio a fin, reproducir un informe de error, escribir un informe de mejoras, comparar dos versiones o probar un sitio web en teléfonos. Un uso por ejecución, elegido con los parámetros de arriba.

<details>
<summary>Los seis usos, uno por uno</summary>

| Uso | Lo que obtienes |
|---|---|
| **Explorar como usuarios nuevos** (por defecto) | Cada persona intenta alcanzar su objetivo y cuenta lo que se lo impide, con capturas numeradas. |
| **Recorrer una función de principio a fin** | Tu propio brief manda a cada agente por una mecánica completa: una reserva en varios pasos, un editor con deshacer, una sincronización entre dos pantallas. Los agentes tocan, mantienen pulsado, deslizan y escriben, salen de la app y vuelven, la reinician para comprobar qué se guardó o abren un enlace profundo para empezar directamente en la función, y un brief puede subir el presupuesto de unas 30 acciones. [El de AnkiDroid](../../briefs/ankidroid.md) encontró el campo del reverso de una tarjeta nueva tapado por el teclado. |
| **Reproducir un informe de error** | En cada teléfono: das un issue o los pasos, y cada agente responde sí, no o no está claro, con capturas ([briefs/reproduce.md](../../briefs/reproduce.md)). |
| **Obtener un informe de mejoras** | Cada persona usa la app una vez y luego dice dónde dudó, qué esperaba y qué cambiaría primero, por área e impacto ([briefs/improve.md](../../briefs/improve.md)). |
| **Comparar dos versiones** | Las mismas personas en dos ramas o builds, y luego una tabla: objetivos alcanzados, acciones, puntuaciones, errores vistos en una sola versión ([docs/compare-versions.md](../../docs/compare-versions.md)). Una comprobación antes de un test A/B real, no un sustituto. |
| **Probar un sitio web en teléfonos** | Las mismas personas en el navegador de un teléfono, en cualquier sitio o app web. Funciona en los runners Linux gratuitos ([configuración](docs/configuration.md)). |

</details>

**Usar un modelo más barato**: Claude Haiku, o cualquier API compatible con Anthropic (OpenRouter, DeepSeek, Kimi, GLM, MiniMax, Qwen). Los hallazgos dependen de lo bien que el modelo lea las capturas y razone ([docs/cheaper-models.md](../../docs/cheaper-models.md)).

Maestro o Appium ejecutan las pruebas que tú escribes. Estos agentes buscan lo que nadie pensó en probar: [comparativa](../../docs/compare.md).

## Ver todas las pantallas en un mapa

<a href="https://pierridotite.github.io/mobile-agent-testers/"><img src="../../assets/dashboard.png" alt="El dashboard: todas las pantallas de la app en un mapa, un carril de color por tester en cada flecha, un mapa de calor en cada pantalla y la pantalla seleccionada a la derecha" width="100%"></a>

Todas las pantallas a las que llegaron los testers, con el recorrido de cada uno en su propio color y un mapa de calor de dónde tocaron. Elige un dispositivo en el menú Device para ver las pantallas con su forma (teléfono o tableta) y su propio mapa de calor. Comenta una pantalla o convierte lo que falla en ella en una comprobación.

<p align="center"><a href="https://pierridotite.github.io/mobile-agent-testers/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/demo-try-dark.svg"><img src="../../assets/demo-try-light.svg" alt="Prueba la demo en tu navegador" width="190" height="54"></picture></a></p>

En tu propia ejecución: `python3 scripts/dashboard.py runs/<id>`. Funciona en tu máquina y los resultados nunca salen de ella ([docs/dashboard.md](../../docs/dashboard.md)).

## Cada bug se convierte en un test

Un tester que encuentra un bug siguió un recorrido que ningún script habría escrito. Cada tester de Android guarda ese recorrido como una traza, con cada toque nombrado según el elemento que estaba bajo el dedo. Con `-f replay_path=true`, el recorrido se reproduce en el mismo teléfono justo después del agente, sin modelo. Una comprobación añadida en el mapa hace que el bug forme parte del test: la reproducción dice `bug` mientras sigue ahí y `fixed` cuando desaparece ([docs/replay.md](../../docs/replay.md)).

Las trazas siguen Explore-Compile-Replay (ECR), mi formato abierto que compila el recorrido de un agente en un flujo de [Maestro](https://maestro.dev). Solo Android por ahora. ECR tiene su propio repositorio y un artículo, medido en LocalSend con trazas grabadas por estos testers: ninguna regresión inyectada terminó en verde, y se aceptó una reparación de un solo paso para 25 de las 26 trazas rotas por un texto reformulado.

<p align="center">
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a>
<a href="https://github.com/pierridotite/explore-compile-replay"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/ecr-repo-button-dark.svg"><img src="../../assets/ecr-repo-button-light.svg" alt="Open the ECR repository on GitHub" width="250" height="40"></picture></a>
<br>
<sub><a href="https://github.com/pierridotite/explore-compile-replay#paper">Citarlo (BibTeX)</a></sub>
</p>

## Ejecuciones reales

Ejecuciones reales en apps de código abierto, sin nada plantado. En [LocalSend](https://github.com/localsend/localsend) (Flutter, 100 000 estrellas), 20 teléfonos en 14 idiomas encontraron 46 errores distintos en 69 minutos, por 4,62 $ de uso del modelo. Uno es bloqueante: en un iPhone SE en sueco con el texto más grande, no se puede enviar ningún mensaje de texto.

<details>
<summary>Las tres ejecuciones: LocalSend, AnkiDroid y el ejemplo de animaciones de Flutter</summary>

| App | Teléfonos | Lo que encontraron los agentes | Tiempo, uso del modelo |
|---|---|---|---|
| [LocalSend](https://github.com/localsend/localsend) (Flutter, 100 000 estrellas) | 20: 10 Android, 10 iOS, 14 idiomas | 46 errores distintos, 1 bloqueante: en un iPhone SE en sueco con el texto más grande, no se puede enviar ningún mensaje de texto | 69 min, 4,62 $ |
| [AnkiDroid](https://github.com/ankidroid/Anki-Android) (Kotlin, 12 000 estrellas, APK publicado) | 10 Android | 43 problemas distintos, entre ellos los botones de respuesta cortados por la mitad con la fuente al 200 % y «Get started» en inglés en tres idiomas | menos de 10 min, 4,69 $ |
| [Ejemplo de animaciones de Flutter](https://github.com/flutter/packages/tree/main/packages/animations/example) | 1 Android, 1 iOS | La misma errata, encontrada por los dos agentes cada uno por su cuenta, y una app que ignora el modo oscuro | 19 min, 0,47 $ |

</details>

En LocalSend, 34 de los 46 errores no tenían nada que ver con el tamaño del texto ni con la accesibilidad: flujos rotos, fallos silenciosos, traducciones que faltan, diseños de tableta. Capturas, cada hallazgo y los comandos para volver a ejecutarlos: [docs/examples.es.md](docs/examples.md).

**¿Probaste tu propia app?** [Añádela a esta lista](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=show-your-app.yml): la app, los teléfonos, lo que encontraron los agentes y un enlace público (tu ejecución, o la issue que abriste en el repositorio de la app). Las apps con un bug reportado a sus autores van primero. Una vez en la lista, pon [la insignia](../../docs/share.md#the-badge) en tu README.

## Contribuir

[Hay issues listas para tomar](https://github.com/pierridotite/mobile-agent-testers/issues/9), algunas de ellas [good first issues](https://github.com/pierridotite/mobile-agent-testers/labels/good%20first%20issue): nuevas personas, otro CLI de agente, GitLab CI, traducciones. Comenta en la que tomes para que dos personas no hagan lo mismo. [CONTRIBUTING.md](../../CONTRIBUTING.md) dice por dónde empieza cada una y cómo probarla sin conexión. ¿Te fusionaron un pull request o lo probaste en tu app? [Muestra tu trabajo](../../docs/share.md).

## Versión alojada para equipos (en estudio)

El flujo de este repo sigue siendo gratis, de código abierto y completo. Estoy estudiando una versión alojada para equipos con apps privadas: runners de macOS incluidos (en un repo privado, GitHub cuenta cada minuto de macOS diez veces) y un panel web para compartir los informes con todo el equipo, product managers incluidos.

¿Le serviría a tu equipo? [Responde tres preguntas](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=teams.yml) o [escríbeme por LinkedIn](https://www.linkedin.com/in/pierre-raffalli/). ¿Ya lo probaste con tu app? [Cuéntame qué encontró y qué te frenó](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=usage-feedback.yml).

## Historial de estrellas

<a href="https://star-history.com/#pierridotite/mobile-agent-testers&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date" alt="Star History Chart"></picture></a>

## Créditos

[Claude Code](https://docs.claude.com/en/docs/claude-code) ·
[AXe](https://github.com/cameroncooke/axe) ·
[android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner)

## Colaboradores

Gracias a todas las personas que han contribuido. ¿Quieres ayudar? [Empieza aquí](../../CONTRIBUTING.md).

<a href="https://github.com/pierridotite/mobile-agent-testers/graphs/contributors"><img src="https://contrib.rocks/image?repo=pierridotite/mobile-agent-testers" alt="Contributors" /></a>

Hecho por Pierre Raffalli · [LinkedIn](https://www.linkedin.com/in/pierre-raffalli/) · [GitHub](https://github.com/pierridotite) · licencia MIT
