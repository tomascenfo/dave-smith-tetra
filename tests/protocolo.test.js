// Comprueba el protocolo de las dos páginas sin Tetra: node tests/protocolo.test.js
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const raiz = path.join(__dirname, '..');

for (const archivo of ['editor-tetra.html', 'tetra-en-vivo.html']) {
  const html = fs.readFileSync(path.join(raiz, archivo), 'utf8');
  const js = html.slice(html.lastIndexOf('<script>') + 8, html.lastIndexOf('</script>'));
  // Solo datos, SysEx y MIDI: lo que no necesita pantalla.
  const nucleo = js.slice(0, js.indexOf('/* ================= Controles'));
  const t = vm.runInNewContext(nucleo + ';({P,TPL,DEST,LEN,initPatch,getName,pack,unpack,clean,bufMsg,progMsg,parseSyx,byN})',
    { console, setTimeout, clearTimeout, TextEncoder });
  const igual = (a, b) => assert.deepStrictEqual(Array.from(a), Array.from(b));

  // Empaquetado de 8 a 7 bits, ida y vuelta
  const datos = Uint8Array.from({ length: t.LEN }, (_, i) => (i * 73 + 11) & 255);
  const p = t.pack(datos);
  assert.strictEqual(p.length, 439);
  assert(p.every(b => b < 128));
  igual(t.unpack(p).slice(0, t.LEN), datos);

  // Mensajes completos con cada punto de partida
  for (const [nombre, cambios] of Object.entries(t.TPL)) {
    const d = t.initPatch(cambios, nombre);
    const b = t.parseSyx(t.bufMsg(d)), g = t.parseSyx(t.progMsg(d, 3, 127));
    assert.strictEqual(b.kind, 'buffer');
    assert.strictEqual(g.slot, 511);
    igual(b.data, t.clean(d));
    igual(g.data, t.clean(d));
    assert.strictEqual(t.getName(d), nombre.normalize('NFD').replace(/[^\x20-\x7e]/g, ''));
    for (const q of Object.values(t.P)) assert(d[q.o] >= (q.min || 0) && d[q.o] <= q.max, `${nombre}: ${q.k}`);
  }

  // Tabla de parámetros sin posiciones ni NRPN repetidos
  const lista = Object.values(t.P), nrpn = lista.filter(q => q.n != null);
  assert.strictEqual(new Set(lista.map(q => q.o)).size, lista.length);
  assert.strictEqual(new Set(nrpn.map(q => q.n)).size, nrpn.length);
  assert.strictEqual(t.DEST.length, 48);
  assert.strictEqual(t.parseSyx([0xF0, 0x41, 0x10, 0xF7]), null);
  console.log(`${archivo}: bien (${lista.length} parámetros por capa)`);
}
