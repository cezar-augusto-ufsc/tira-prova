# Tira-Prova

"Tirar a prova" é conferir se a conta está certa. O Tira-Prova transforma slides, listas de exercícios e provas antigas num caderno de estudos interativo: um único arquivo HTML que abre no celular ou no computador, sem internet.

## O que o caderno tem

- Uma visão geral da matéria antes das fórmulas
- O método do professor, com etiquetas que abrem a explicação sem sair da questão
- Questões com dicas e resolução passo a passo, escondida até a pessoa tentar
- Treino misto e uma lista do que revisar hoje, conforme os acertos e erros
- Botões em português, inglês e espanhol, e tema claro ou escuro

## Como usar

Anexe o material da matéria e peça, por exemplo:

- "Faz um caderno pra minha prova de circuitos, dia 12"
- "Quero aprender derivadas do zero, monta um caderno"
- "Resolve essa lista num caderno, do jeito do professor"

O Claude pode errar contas. O caderno mostra como conferir cada resposta, mas compare com o gabarito e com o professor.

## Se algo der errado

- **Os botões não funcionam:** baixe o arquivo e abra no Chrome ou no Safari. A prévia de alguns aplicativos não roda a página.
- **O progresso sumiu:** ele fica só no navegador em que você estudou.
- **O caderno não foi montado:** ligue a execução de código e criação de arquivos nas configurações do Claude.

Dúvidas, erros ou problemas de segurança: abra uma *issue* neste repositório.

## English

Tira-Prova turns slides, problem sets and past exams into an interactive study notebook: one HTML file that works offline on phone or computer. Attach your course material and ask "make me a study notebook for my exam on the 12th". Notebooks can be written in any language; buttons come in Portuguese, English and Spanish. The skill's own instructions are in Portuguese. For support or security reports, open an issue in this repository.

## What it runs, and data

- `scripts/montar.py` joins the content written by Claude with the bundled styles and scripts into one HTML file. Python standard library only.
- `scripts/testar.py` is optional. It opens that file in a local headless browser, with the network turned off, to take screenshots. It needs Playwright, which it does not install.
- The plugin makes no network requests, has no connectors or hooks, and collects no data.
- The notebook saves study progress only in the reader's own browser (localStorage).

## Bundled third-party files

- `assets/mathjax-tex-svg.js` is the unmodified `es5/tex-svg.js` from the npm package `mathjax@3.2.2` (Apache 2.0). It is included so formulas render offline. SHA-256: `d4295dc33744836935c1399feece5159577b34c5c8ffb9f1c6324cd82e03a882`
- `assets/fontes.css` embeds the fonts Inter, Space Grotesk and Caveat, from Fontsource (SIL Open Font License).

License texts are in `skills/tira-prova/assets/licencas/`. Everything else is under the MIT license.
