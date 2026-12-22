#!/usr/bin/env python3
"""Abre o caderno sem internet em celular e computador, usa os botões e tira fotos.

uso: python testar.py caderno.html pasta_fotos
Precisa de playwright e de um Chrome/Chromium. Sem eles, confira a página de outro jeito.
"""
import shutil, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

arq, fotos = Path(sys.argv[1]).resolve(), Path(sys.argv[2]); fotos.mkdir(parents=True, exist_ok=True)
exe = next((p for p in map(shutil.which, ("google-chrome", "chromium", "chromium-browser")) if p), None)
prob = []
with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=exe, args=["--no-sandbox"]) if exe else pw.chromium.launch()
    for nome, w, h in (("celular", 390, 844), ("computador", 1200, 850)):
        cx = nav.new_context(viewport={"width": w, "height": h}, offline=True, reduced_motion="reduce"); pg = cx.new_page()
        pg.on("pageerror", lambda e: prob.append(f"{nome}: erro de script: {e}"))
        pg.goto(arq.as_uri())
        if pg.evaluate("!!window.MathJax"):
            pg.wait_for_function("window.MathJax.startup&&MathJax.startup.promise", timeout=60000); pg.evaluate("MathJax.startup.promise")
        ruins = pg.evaluate("[...document.querySelectorAll('[data-mml-node=merror]')].map(e=>e.textContent.slice(0,80))")
        prob += [f"{nome}: fórmula com erro: {r}" for r in ruins]
        pg.screenshot(path=fotos / f"{nome}-1-inicio.png")
        pg.evaluate("document.querySelectorAll('.q').forEach(q=>q.querySelectorAll('.acoes button')[2].click())")
        if pg.evaluate("[...document.querySelectorAll('.q .resp')].some(r=>!r.offsetHeight)"): prob.append(f"{nome}: alguma resposta não abre")
        larg = pg.evaluate("""()=>{const W=innerWidth;return [...document.querySelectorAll('main *')].filter(e=>{const r=e.getBoundingClientRect();
          return r.width&&r.right>W+1&&!e.closest('mjx-container,.rola,.eq,svg')}).slice(0,5).map(e=>e.tagName+'.'+e.className+': '+e.textContent.slice(0,40))}""")
        prob += [f"{nome}: passa da largura da tela: {x}" for x in larg]
        if pg.evaluate("(()=>{const r=[...document.querySelectorAll('.barra nav a')].map(a=>a.getBoundingClientRect());return r.some((x,i)=>i&&x.left<r[i-1].right-1)})()"): prob.append(f"{nome}: abas sobrepostas")
        alt = pg.evaluate("document.documentElement.scrollHeight")
        pg.screenshot(path=fotos / f"{nome}-2-tudo-aberto.png", full_page=alt < 15000)
        if alt >= 15000:  # página longa: uma foto por seção
            for i, s in enumerate(pg.query_selector_all("main section")): s.screenshot(path=fotos / f"{nome}-secao-{i+1:02}.png")
        mt = pg.query_selector(".q a.mt")
        if mt:
            mt.click(); pg.wait_for_timeout(150)
            if not pg.evaluate("document.querySelector('dialog').open"): prob.append(f"{nome}: painel do método não abre")
            pg.screenshot(path=fotos / f"{nome}-3-metodo.png")
        cx.close()
    nav.close()
print("\n".join("PROBLEMA: " + p for p in prob) or "ok: sem problemas"); print("fotos em", fotos); sys.exit(bool(prob))
