"""Recorre las dos páginas con un Tetra simulado.
pip install playwright && playwright install chromium && python3 tests/interfaz.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parent.parent
S = R / 'tests' / 'salida'
S.mkdir(exist_ok=True)

# Tetra simulado: contesta pedidos, guarda programas y anota los NRPN que recibe.
TETRA = """
(() => {
  const T = window.tetra = {mem: {}, edit: null, nrpn: [], notas: 0};
  const inp = {id: 'i', name: 'Tetra', state: 'connected', onmidimessage: null};
  const di = m => setTimeout(() => inp.onmidimessage?.({data: Uint8Array.from(m)}), 5);
  const nuevo = n => pack(initPatch(TPL.Bajo, n));
  const out = {id: 'o', name: 'Tetra', state: 'connected', send(m) {
    m = [...m];
    if (m[0] === 0xF0) {
      const lugar = m[4] * 128 + m[5];
      if (m[3] === 6) di([0xF0, 1, 0x26, 3, ...(T.edit ||= nuevo('Del Tetra')), 0xF7]);
      if (m[3] === 5) di([0xF0, 1, 0x26, 2, m[4], m[5], ...(T.mem[lugar] ||= nuevo('Prog ' + lugar)), 0xF7]);
      if (m[3] === 3) T.edit = m.slice(4, -1);
      if (m[3] === 2) T.mem[lugar] = m.slice(6, -1);
    } else if ((m[0] & 0xF0) === 0xB0 && m[1] === 99) T.nrpn.push([m[2] * 128 + m[5], m[8] * 128 + m[11]]);
    else if ((m[0] & 0xF0) === 0x90) T.notas++;
  }};
  T.di = di;
  navigator.requestMIDIAccess = async () => ({inputs: new Map([['i', inp]]), outputs: new Map([['o', out]])});
})()
"""

with sync_playwright() as p:
    b = p.chromium.launch()
    for archivo in ['editor-tetra.html', 'tetra-en-vivo.html']:
        errores = []
        g = b.new_page(viewport={'width': 1840, 'height': 905})
        g.on('pageerror', lambda e: errores.append(str(e)))
        g.goto((R / archivo).as_uri())
        g.evaluate(TETRA)
        g.click('#cbtn')
        g.wait_for_selector('#cbtn.ok')
        g.wait_for_selector('#conn', state='hidden')
        assert g.input_value('#pname') == 'Del Tetra'

        # Un control de la página llega como NRPN, en la capa A y en la B
        g.evaluate("set('cut', 77)")
        g.wait_for_function("tetra.nrpn.some(x => x[0] === 15 && x[1] === 77)")
        g.locator('#layers button').nth(1).click()
        g.evaluate("set('cut', 140)")
        g.wait_for_function("tetra.nrpn.some(x => x[0] === 215 && x[1] === 140)")
        g.locator('#layers button').nth(0).click()

        # Una perilla del Tetra mueve la página
        g.evaluate("tetra.di([0xB0,99,0]);tetra.di([0xB0,98,16]);tetra.di([0xB0,6,0]);tetra.di([0xB0,38,99])")
        g.wait_for_function("get('res') === 99")
        g.click('#undo')
        assert g.evaluate("get('res')") != 99

        # Tocar desde la computadora
        g.locator('body').press('a')
        g.wait_for_function("tetra.notas > 0")

        # Guardar deja copia de lo reemplazado y comprueba lo escrito
        g.click('#save')
        g.fill('#sname', 'PRUEBA')
        g.select_option('#sb', label='2')
        g.fill('#sn', '5')
        g.wait_for_selector('#occ:has-text("Prog 132")')
        g.click('#totetra')
        g.wait_for_selector('#toast:has-text("Guardado en el Tetra")')
        assert g.evaluate("getName(unpack(tetra.mem[132]))") == 'PRUEBA'
        assert g.evaluate("getName(lib.back[0].data)") == 'Prog 132'

        if 'vivo' in archivo:
            e = g.locator('#scenes button')
            e.nth(0).click()
            g.evaluate("set('cut', 20)")
            e.nth(1).click()
            e.nth(0).click()
            assert g.evaluate("get('cut')") == 77
            e.nth(1).click()
            assert g.evaluate("get('cut')") == 20
        else:
            for t in g.locator('nav [role=tab]').all():
                t.click()
                g.screenshot(path=S / f"editor-{t.get_attribute('data-t')}.png")
        g.wait_for_timeout(300)
        g.screenshot(path=S / (archivo + '.png'))
        assert not errores, errores
        print(archivo + ': bien')
        g.close()
    b.close()
