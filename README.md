# Dave Smith Tetra en el navegador

Dos aplicaciones web para el sintetizador **Dave Smith Instruments Tetra**: una para programar sonidos y otra para tocar en vivo. Cada una es una sola página. No hay que instalar programas.

| | Para qué sirve |
| --- | --- |
| **[Programar](https://tomascenfo.github.io/dave-smith-tetra/editor-tetra.html)** | Crear y editar sonidos con calma, ver qué se está moviendo y ordenar la biblioteca |
| **[En vivo](https://tomascenfo.github.io/dave-smith-tetra/tetra-en-vivo.html)** | Mover el sonido mientras toca, con las perillas en una sola pantalla y ocho escenas |

*Unofficial web-based editor and live control panel for the Dave Smith Instruments Tetra synthesizer, using the Web MIDI API. The interface is in Spanish.*

## Programar

![Editor para programar el Tetra](programar.png)

## En vivo

![Panel para tocar el Tetra en vivo](en-vivo.png)

## Antecedentes

El Tetra es un gran instrumento: cuatro voces con camino de señal totalmente analógico, dos osciladores y dos subosciladores por voz, filtro Curtis de 2 o 4 polos y un secuenciador de 4 pistas por 16 pasos ([especificaciones](https://sequential.com/product/tetra/)). Todo eso cabe en una caja pequeña con pocas perillas, y ahí está el problema: programarlo desde el panel es lento, y casi todo queda detrás de menús.

La respuesta original era un editor gratuito para computadora, hecho por SoundTower. Ese camino envejeció:

- Sequential, la empresa que antes se llamaba Dave Smith Instruments, indica que el Tetra [ya no se fabrica](https://sequential.com/product/tetra/).
- SoundTower informó en 2024 que el soporte del editor gratuito, Tetra LE, [fue descontinuado](https://forum.sequential.com/index.php?topic=4288.0).
- SoundTower mantiene un [editor de pago](https://www.soundtower.com/tetra/tetra_sa.html), que anuncia como compatible con Windows 10 y 11 y con Mac Apple Silicon.

El programa que acompañaba al instrumento quedó obsoleto. El instrumento no. El Tetra sigue hablando MIDI por USB, su protocolo está publicado en el [manual](https://sequential.com/downloads/tetra/doc/Tetra_Manual_v.1.3.pdf) y los navegadores actuales pueden comunicarse con aparatos MIDI. Con eso, una página web basta para darle una interfaz clara y convertirlo otra vez en un sintetizador útil, tanto para diseñar sonidos como para tocar.

Este proyecto sigue la misma idea que el [editor web para el BOSS GP-10](https://github.com/tomascenfo/boss-gp-10-editor): rescatar un buen equipo cuyo software se quedó atrás.

## Qué hacen

Las dos aplicaciones:

- Editan las capas A y B, y mueven el Tetra al instante.
- Siguen las perillas del Tetra cuando usted las mueve en el equipo.
- Explican cada control en español, con el nombre que tiene en la pantalla del Tetra.
- Crean sonidos desde siete puntos de partida o variando el actual.
- Deshacen cambios y permiten comparar con el original.
- Leen los bancos del Tetra, buscan por nombre y abren o descargan archivos `.syx`.
- Se tocan con el teclado de la computadora, el mouse u otro teclado MIDI.

Solo en **Programar**:

- Ondas, filtro y envolventes dibujados; el filtro y las envolventes se editan arrastrando.
- Un radar que muestra qué modulaciones están activas y qué mueven.
- Secuencias que se dibujan con el mouse.
- Perillas asignables, botón Push It y copia entre capas.

Solo en **En vivo**:

- Casi todos los parámetros como perillas, en una pantalla que se ajusta a la ventana.
- Ocho escenas que cambian de sonido con un clic.
- Pantalla completa, y la opción de esconder el teclado.

## Requisitos

- Un Tetra conectado por USB o por una interfaz MIDI.
- Google Chrome o Microsoft Edge en una computadora.
- En el menú Global del Tetra: **MIDI SysEx** en On, **Parameter Receive** en All o NRPN y **Parameter Send** en NRPN.

## Cómo empezar

1. Conecte el Tetra, enciéndalo y déjelo en modo Program.
2. Cierre el editor de SoundTower y los programas de música. En Windows, solo uno puede ocupar el Tetra.
3. Abra una de las dos aplicaciones, pulse **Conectar** y acepte el permiso MIDI.
4. Antes de guardar por primera vez, lea los cuatro bancos en **Biblioteca** y descárguelos como `.syx`.

También puede descargar `editor-tetra.html` o `tetra-en-vivo.html` y abrirlos sin conexión a internet. La [guía de uso](docs/guia-de-uso.md) explica cada función y qué hacer si algo falla.

## Privacidad

Las páginas hablan directamente con el Tetra desde su navegador. No envían sonidos ni datos a ningún servidor. La biblioteca y las escenas quedan guardadas en ese navegador.

## Estado y límites

- Las pruebas automáticas usan un Tetra simulado. No sustituyen una prueba con el equipo.
- Guardar reemplaza lo que había en ese número. La aplicación copia antes el sonido anterior y luego comprueba lo escrito. Aun así, haga un respaldo.
- Trabajan con programas, no con combos.
- Si borra los datos del navegador, se pierden la biblioteca y las escenas. Descargue lo importante como `.syx`.

## Cómo se desarrolló

Las aplicaciones fueron desarrolladas con **Claude Opus 5.6**, el modelo de inteligencia artificial de Anthropic, a partir de una conversación en español. Tomás de Camino Beck planteó la necesidad y dirigió el proyecto. Claude escribió el código, las pruebas y esta documentación.

Más detalles en [Cómo está hecho](docs/como-esta-hecho.md).

## Estructura

| Ruta | Contenido |
| --- | --- |
| `index.html` | Portada para elegir la aplicación |
| `editor-tetra.html` | Aplicación para programar |
| `tetra-en-vivo.html` | Aplicación para tocar en vivo |
| `docs/` | Guía de uso y notas técnicas |
| `tests/` | Pruebas del protocolo y de la interfaz |

## Créditos y licencia

- Protocolo: [manual del Tetra](https://sequential.com/downloads/tetra/doc/Tetra_Manual_v.1.3.pdf), publicado por Dave Smith Instruments.
- Tipografías incluidas en las páginas: [Barlow](https://github.com/jpt/barlow), [Josefin Sans](https://fonts.google.com/specimen/Josefin+Sans) y [Share Tech Mono](https://fonts.google.com/specimen/Share+Tech+Mono), con licencia [SIL OFL 1.1](https://openfontlicense.org/).

Este repositorio todavía no declara una licencia.

Dave Smith Instruments, Sequential, Tetra y SoundTower son nombres o marcas de sus dueños. Este proyecto es independiente: no está afiliado a ellos ni cuenta con su respaldo. Úselo bajo su propia responsabilidad.
