# Guía de uso

## Cuál abrir

- **Programar** (`editor-tetra.html`): para construir un sonido, entenderlo y ordenar la biblioteca.
- **En vivo** (`tetra-en-vivo.html`): para tocar y mover el sonido sin cambiar de pestaña.

Abiertas desde la misma dirección web, comparten el sonido actual y la biblioteca. Puede empezar un sonido en una y seguir en la otra. Use una a la vez: si las dos están abiertas, la última que guarde reemplaza los datos de la otra.

## Conectar

Pulse **Conectar** y acepte el permiso MIDI. La página busca el Tetra y trae el sonido que tiene cargado. Si no lo encuentra, elija los puertos a mano en la misma ventana.

Ajustes del menú Global del Tetra:

| Ajuste | Valor |
| --- | --- |
| MIDI SysEx | On |
| Parameter Receive | All o NRPN |
| Parameter Send | NRPN |
| MIDI Channel | El mismo que en la página; con All sirve cualquiera |

## Mover los controles

- Arrastre la perilla, o use la rueda del mouse o las flechas. En **Programar**, la rueda actúa sobre la perilla que tenga seleccionada.
- **Mayúsculas** mientras arrastra: ajuste fino.
- **Doble clic**, o la tecla Suprimir: valor inicial.
- **Capa A** y **Capa B** eligen qué capa se edita. Para oír las dos, ponga las capas en Apiladas o Dividido.
- **Deshacer** y **Rehacer**: `Ctrl + Z` y `Ctrl + Y`.
- **Comparar** alterna entre el original y sus cambios. Mientras oye el original no se puede editar.

## Crear un sonido

**Empezar de…** ofrece siete puntos de partida: inicial, bajo, solo, colchón, pulsado, metales y percusión. **Variar** cambia el sonido actual poco, bastante o mucho. Nada se reemplaza en la memoria del Tetra hasta que guarde.

## Secuenciador

Hay cuatro pistas de 16 pasos. Elija qué mueve cada pista y encienda el secuenciador; corre mientras mantiene una tecla presionada.

- En **Programar**, dibuje la secuencia arrastrando el mouse.
- En **En vivo**, cada paso es una perilla.
- **Clic derecho** sobre un paso de la pista 1: silencio.

## Escenas (En vivo)

- Clic en un número vacío: guarda el sonido actual.
- Clic en uno guardado: cambia a ese sonido.
- **Mayúsculas + clic**, o clic derecho: lo reemplaza con el sonido actual.

Las escenas quedan en el navegador, no en la memoria del Tetra.

## Tocar desde la computadora

Las teclas `A` a `Ñ` son las blancas y la fila de arriba, las negras. `Z` y `X` cambian de octava. **Sostener** deja sonando las notas y **Callar** las apaga todas.

## Guardar

**Guardar** pide nombre, banco y número. Antes de escribir muestra qué sonido hay en ese lugar y guarda una copia en **Biblioteca**, **Reemplazados**. Después lee de nuevo y confirma. También puede guardar en **Mis sonidos**, dentro del navegador, o descargar un `.syx`.

## Biblioteca y respaldo

1. Abra **Biblioteca** y elija un banco.
2. Pulse **Leer banco**.
3. Pulse **Descargar .syx**.
4. Repita con los cuatro bancos.

**Abrir archivo .syx** agrega un archivo como colección. Los combos se omiten.

## Si algo falla

| Síntoma | Qué hacer |
| --- | --- |
| No aparece ningún aparato MIDI | Pruebe otro cable USB, sin hub. Muchos cables solo cargan y no llevan datos |
| El Tetra aparece, pero no contesta | Cierre SoundTower y los programas de música, y revise que MIDI SysEx esté en On |
| El navegador negó el permiso | Pulse el ícono junto a la dirección, permita los dispositivos MIDI y conecte de nuevo |
| La página no obedece a las perillas del Tetra | Ponga Parameter Send en NRPN |
| El Tetra no obedece a la página | Ponga Parameter Receive en All o NRPN, y revise el canal |
| La capa B no suena | Ponga las capas en Apiladas o Dividido |
| No se oye nada | Siga el aviso amarillo de la página: señala el control que tiene el sonido cerrado |
