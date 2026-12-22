---
name: tira-prova
description: Cria um caderno de estudos interativo (página HTML que funciona sem internet) a partir de slides, listas, provas antigas ou só de um tema, com fórmulas, métodos do professor, questões resolvidas passo a passo e treino de revisão. Use sempre que alguém pedir caderno, material ou guia de estudo, resumo pra prova, lista resolvida pra estudar, ou disser que tem prova e quer aprender a matéria, mesmo sem falar "caderno", ou chamar o Tira-Prova. Não use pra tirar uma dúvida pontual nem pra só corrigir um exercício.
---

# Tira-Prova: caderno de estudos

O caderno é uma página única em que a pessoa entende a matéria, vê o método do professor aplicado e treina sem olhar a resposta. O objetivo é ela conseguir resolver sozinha no dia da prova. Um resumo bonito que só se relê não faz isso.

O visual e as interações já vêm prontos em `assets/`. Você escreve só o conteúdo, e `scripts/montar.py` junta tudo. Gaste seu esforço na explicação e nas contas.

## 1. Entender o pedido

Leia o que veio anexado antes de perguntar. Faça no máximo uma rodada curta de perguntas, só sobre o que muda o caderno e não está nos arquivos:

- data da prova e quanto tempo há pra estudar
- o que cai, e se o professor tem um jeito próprio de resolver
- de onde a pessoa parte (nunca viu, viu e não entendeu, só precisa treinar)
- pra quem é, se não for pra ela mesma

Se ela não responder ou pedir pra seguir, assuma um iniciante com pouco tempo e diga isso em uma linha. Escreva o caderno no idioma da pessoa.

## 2. Ler o material

Leia todas as páginas. Slides e listas têm figuras com dados que o texto extraído perde, então olhe também a imagem das páginas com figura, gráfico ou manuscrito. Anote:

- **Método do professor:** ordem dos passos, notação, convenções de sinal, arredondamento. É nele que a pessoa será corrigida, então ele vale mais que o método do livro. Se ele estiver errado, avise e mostre onde.
- **O que mais cai:** provas antigas pesam mais que listas, e listas pesam mais que slides.
- **Pré-requisitos** que o material usa sem explicar.

Sem material, monte a partir do tema. Nesse caso não invente "jeito do professor" e diga que o caderno segue o tratamento usual.

## 3. Resolver antes de escrever

Resolva todas as questões que vão entrar e confira por um segundo caminho: código, substituição, unidade ou caso limite. Compare com o gabarito, se houver. Quando não bater, refaça. Se a diferença continuar, mostre as duas respostas no caderno e explique de onde ela vem. Copiar um gabarito errado faz a pessoa achar que ela errou.

Em matérias sem conta, o equivalente é conferir cada afirmação no material e marcar o que veio de fora dele.

Com muitas questões, resolva por completo as que cobrem cada método e mapeie as outras numa tabela ("mesma receita da Q4"). Diga à pessoa o que ficou de fora.

## 4. Escrever o conteúdo

Leia `references/como-explicar.md` antes de escrever: ele diz como construir cada explicação e cada questão, e por quê. Abra `assets/exemplo.html` pra ver todos os componentes em uso, e copie a estrutura dele para um `conteudo.html` seu.

Ordem que costuma funcionar:

1. **Capa:** o que cai, e o caminho mais curto pra quem tem pouco tempo.
2. **Mapa:** o que está acontecendo, em linguagem comum, antes de qualquer fórmula.
3. **Uma seção por assunto:** ideia, fórmula com variáveis, método, pegadinha, pergunta sem olhar.
4. **Questões:** guiada, depois com lacunas, depois por conta própria.
5. **Treino misto:** a `<section data-treino>` vazia. Os botões e a agenda de revisão aparecem sozinhos.
6. **Véspera:** tabela "o enunciado pede / faça", se a prova estiver perto.

Componentes disponíveis:

| Pra quê | Marcação |
|---|---|
| Fórmula de saber de cor | `.cx.formula` + `dl.vars` |
| Onde se erra | `.cx.alerta` |
| Como conferir a conta | `.cx.confere` |
| Jeito do professor | `.cx.prof` |
| Recado pessoal, se pedirem | `.cx.recado` |
| Método com código (M1, M2...) | `article.metodo#m1`, citado com `<a class="mt" href="#m1">M1</a>` |
| Pergunta sem olhar | `details.lembrar` |
| Parte pra pessoa completar | `span.lacuna` |
| Questão | `article.q` com `.enun`, `.dicas`, `.passos`, `.resp`, `.porque`, e `data-tema` |
| Tabela larga | dentro de `.rola` |
| Figura do enunciado | `figure.scan > img` com `alt` |
| Simulador | `.sim` + um `<script>` seu, entre chaves; SVG com uns 400 de largura, pra letra não sumir no celular |

Fórmulas usam `\( \)` e `\[ \]`. Dentro delas escreva `\lt` no lugar de `<`. Ponha uma equação por bloco: várias na mesma linha somem pro lado no celular.

Não mude o significado das cores nem crie cores novas de caixa. Se precisar mexer no visual, ou se perguntarem por que essas cores, leia `references/cores.md`.

## 5. Montar e testar

Os caminhos `scripts/`, `assets/` e `references/` são relativos à pasta desta skill. Grave o caderno na pasta de trabalho, fora dela.

```bash
python3 scripts/montar.py conteudo.html "Caderno_Tema.html" --titulo "Caderno: Tema" --prova AAAA-MM-DD
python3 scripts/testar.py "Caderno_Tema.html" fotos/
```

`--prova` é opcional e ajusta a agenda de revisão. Num caderno em outro idioma, passe `--idioma en` ou `es`; os botões mudam junto.

`montar.py` para se houver erro de estrutura (link quebrado, questão sem resposta, `<` em fórmula) e avisa sobre o que enfraquece o caderno. `testar.py` abre a página sem internet no celular e no computador. Olhe as fotos: texto cortado, figura ilegível e gráfico errado só aparecem ali. Se não houver navegador, diga que não testou o visual.

Não troque o título ao atualizar um caderno já entregue, nem os `id` das questões: o progresso salvo depende deles.

## 6. Entregar

Envie o arquivo `.html`. Se a sessão publicar páginas (artefatos), publique o mesmo arquivo também. Material marcado como confidencial vai só como arquivo.

Na mensagem, em poucas linhas:

- por onde começar, dado o tempo até a prova
- divergências com o gabarito e o que ficou de fora
- como abrir, se for pelo celular: baixar e abrir no navegador. No iPhone, salvar em Arquivos primeiro, porque a prévia do WhatsApp pode não rodar os botões

O progresso fica salvo no navegador de cada pessoa, e não passa de um aparelho pro outro.

Listas de professor e páginas de livro costumam ter direito autoral. Pra uso próprio, cite a origem. Se a pessoa for divulgar o caderno, sugira trocar os enunciados copiados por questões suas no mesmo estilo.
