# Cómo está hecho

## Desarrollo con Claude Opus 5.6

El proyecto se hizo conversando con Claude Opus 5.6, de Anthropic, en diciembre de 2026. Tomás de Camino Beck pidió una forma más simple de programar su Tetra que el panel del equipo y el software disponible. De ahí salió primero el editor y después el panel para tocar en vivo.

## Comunicación con el Tetra

Las páginas usan la [Web MIDI API](https://developer.mozilla.org/docs/Web/API/Web_MIDI_API) con dos tipos de mensaje.

**NRPN**, para mover un control. El número del parámetro y el valor viajan en cuatro mensajes de control: 99, 98, 6 y 38. La capa B usa el número de la capa A más 200.

**SysEx**, para sonidos completos. Todos empiezan con `F0 01 26` y terminan con `F7`:

| Código | Uso | Contenido |
| --- | --- | --- |
| `06` | Pedir el sonido en edición | |
| `05` | Pedir un programa | Banco, número |
| `03` | Sonido en edición | Datos |
| `02` | Programa | Banco, número, datos |

Cada sonido tiene 384 bytes: la capa A desde el 0, el nombre en los bytes 184 a 199 y la capa B desde el 200. MIDI solo admite 7 bits por byte, así que cada grupo de 7 bytes viaja precedido por otro con sus bits altos. En total son 439 bytes.

Algunos parámetros no tienen NRPN en la tabla de la aplicación, como el punto de división o el modo de capas. Al cambiarlos se envía el sonido completo.

## Protección de los datos

- Antes de guardar se lee lo que hay en ese número. Si el Tetra no contesta, no se guarda.
- El sonido anterior queda copiado en la biblioteca.
- Después de guardar se vuelve a leer y se compara.

## Código

JavaScript sin bibliotecas. Cada página contiene su código, sus estilos y sus tipografías, y se edita directamente: no hay paso de compilación.

Las dos comparten casi todo el código: tabla de parámetros, protocolo, biblioteca y teclado. `tetra-en-vivo.html` agrega al final su panel y sus escenas, y reemplaza algunas funciones. **Si corrige algo en la parte común, hágalo en las dos.**

Datos en el navegador (`localStorage`):

| Clave | Contenido |
| --- | --- |
| `tetra-actual`, `tetra-base` | Sonido en edición y su original |
| `tetra-lib` | Biblioteca |
| `tetra-canal` | Canal MIDI |
| `tetra-escenas` | Escenas de la versión en vivo |

## Pruebas

```bash
node tests/protocolo.test.js
pip install playwright && playwright install chromium
python3 tests/interfaz.py
```

La primera comprueba los mensajes y la tabla de parámetros. La segunda recorre las dos páginas con un Tetra simulado: conectar, mover controles en ambos sentidos, tocar, guardar y cambiar de escena. No sustituyen una prueba con el equipo real.
