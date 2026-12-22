#!/usr/bin/env python3
"""Monta o caderno num único .html que funciona sem internet e confere a estrutura.

uso: python montar.py conteudo.html saida.html --titulo "Caderno de X" [--idioma pt-BR] [--prova 2027-03-10]

conteudo.html traz só <header>, {{BARRA}}, <main>, <footer> e scripts próprios (veja assets/exemplo.html).
Imagens locais (<img src="fig/a.jpg">) são embutidas. Só usa a biblioteca padrão.
"""
import argparse, base64, datetime, html, mimetypes, re, sys
from html.parser import HTMLParser
from pathlib import Path

A = Path(__file__).resolve().parent.parent / "assets"
VAZIAS = {"img", "br", "hr", "input", "meta", "link", "source", "col", "wbr", "area", "embed", "track", "base"}


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pilha, self.ids, self.refs, self.qs, self.erros, self.sem_alt = [], [], [], [], [], 0

    def handle_starttag(self, tag, at):
        a = dict(at); cl = (a.get("class") or "").split()
        if a.get("id"): self.ids.append(a["id"])
        if tag == "a" and (a.get("href") or "").startswith("#"): self.refs.append((a["href"][1:], self.getpos()[0]))
        if tag == "img" and not a.get("alt"): self.sem_alt += 1
        if tag == "article" and "q" in cl:
            self.qs.append({"id": a.get("id"), "tema": a.get("data-tema"), "l": self.getpos()[0], "tem": set()})
        if self.qs and any(p[1] for p in self.pilha):
            self.qs[-1]["tem"].update(cl)
        if tag not in VAZIAS: self.pilha.append((tag, tag == "article" and "q" in cl))

    def handle_startendtag(self, tag, at):
        self.handle_starttag(tag, at)
        if tag not in VAZIAS: self.pilha.pop()

    def handle_endtag(self, tag):
        if tag in VAZIAS: return
        if self.pilha and self.pilha[-1][0] == tag: self.pilha.pop(); return
        # </p> e </li> podem ser omitidos no HTML
        while self.pilha and self.pilha[-1][0] in ("p", "li") and self.pilha[-1][0] != tag: self.pilha.pop()
        if self.pilha and self.pilha[-1][0] == tag: self.pilha.pop()
        else: self.erros.append(f"linha {self.getpos()[0]}: </{tag}> sem abertura correspondente")


def conferir(c):
    erros, avisos = [], []
    if "{{BARRA}}" not in c: erros.append("falta o marcador {{BARRA}} entre o <header> e o <main>")
    if "<main" not in c: erros.append("falta o <main>")
    corpo = re.sub(r"<script.*?</script>", lambda m: "\n" * m[0].count("\n"), c, flags=re.S)
    for m in re.finditer(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", corpo, re.S):
        if "<" in (m[1] or m[2] or ""):
            erros.append(f"linha {corpo[:m.start()].count(chr(10))+1}: '<' dentro de fórmula; escreva \\lt ou &lt;")
    if re.search(r"\$\$", corpo): avisos.append("há $$ no texto; as fórmulas usam \\( \\) e \\[ \\]")
    p = Leitor(); p.feed(corpo); erros += p.erros
    for i in {i for i in p.ids if p.ids.count(i) > 1}: erros.append(f"id repetido: {i}")
    for r, l in p.refs:
        if r not in p.ids: erros.append(f"linha {l}: link para #{r}, que não existe")
    for q in p.qs:
        n = q["id"] or f"questão da linha {q['l']}"
        if not q["id"]: erros.append(f"{n}: sem id (o progresso não é salvo)")
        for k, d in (("enun", "enunciado"), ("passos", "passos"), ("resp", "resposta")):
            if k not in q["tem"]: erros.append(f"{n}: falta {d} (.{k})")
        if "mt" not in q["tem"]: avisos.append(f"{n}: nenhum passo cita o método usado")
        if "fonte" not in q["tem"]: avisos.append(f"{n}: não diz de onde veio (.fonte)")
        if not q["tema"]: avisos.append(f"{n}: sem data-tema (o treino misto não alterna assuntos)")
    if p.qs and "data-treino" not in corpo: avisos.append("há questões, mas nenhuma <section data-treino>")
    if p.qs and "dicas" not in corpo: avisos.append("nenhuma questão tem dicas")
    if 'class="lembrar"' not in corpo: avisos.append("nenhuma pergunta de recordação (.lembrar)")
    if p.sem_alt: avisos.append(f"{p.sem_alt} imagem(ns) sem alt")
    return erros, avisos, len(p.qs)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("conteudo"); ap.add_argument("saida")
    ap.add_argument("--titulo", required=True); ap.add_argument("--idioma", default="pt-BR"); ap.add_argument("--prova", default="")
    o = ap.parse_args(); orig = Path(o.conteudo); c = orig.read_text(encoding="utf-8")
    if o.prova: datetime.date.fromisoformat(o.prova)
    erros, avisos, nq = conferir(c)

    def embute(m):
        s = html.unescape(m[2])
        if re.match(r"(data:|https?:)", s):
            if not s.startswith("data:"): avisos.append(f"imagem externa não funciona sem internet: {s}")
            return m[0]
        f = orig.parent / s
        if not f.is_file(): erros.append(f"imagem não encontrada: {s}"); return m[0]
        return f'{m[1]}data:{mimetypes.guess_type(f)[0] or "image/png"};base64,{base64.b64encode(f.read_bytes()).decode()}{m[3]}'
    c = re.sub(r'(<img\b[^>]*?\ssrc=")([^"]+)(")', embute, c)
    for a in avisos: print("aviso:", a)
    if erros:
        for e in erros: print("ERRO:", e)
        sys.exit(1)
    c = c.replace("{{BARRA}}", '<div class="barra"><div class="folha"><nav></nav></div></div>', 1)
    le = lambda n: (A / n).read_text(encoding="utf-8")
    mj = le("mathjax-tex-svg.js").replace("</script", "<\\/script") if re.search(r"\\\(|\\\[", c) else ""
    cfg = "window.MathJax={svg:{fontCache:'global',matchFontHeight:false},options:{enableMenu:false}};"
    prova = f' data-prova="{o.prova}"' if o.prova else ""
    pag = (f'<!DOCTYPE html>\n<html lang="{html.escape(o.idioma)}"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(o.titulo)}</title>'
           f'<style>{le("fontes.css")}{le("caderno.css")}</style></head>\n<body{prova}>\n{c}\n<script>{le("caderno.js")}</script>\n'
           + (f"<script>{cfg}</script><script>{mj}</script>\n" if mj else "") + "</body></html>\n")
    s = Path(o.saida); s.write_text(pag, encoding="utf-8")
    print(f"ok: {s} ({s.stat().st_size/1e6:.1f} MB, {nq} questões)")


if __name__ == "__main__": main()
