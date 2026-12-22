# Cores do caderno

Cor aqui serve pra achar coisas. Cada caneta quer dizer uma coisa só, em todo o caderno.

| Caneta | Significado | Sinal além da cor |
|---|---|---|
| Azul | fórmula, ação | ƒ |
| Vermelho | pegadinha | ! |
| Verde | conferência | ✓ |
| Amarelo marca-texto | jeito do professor, código do método | ✎ |

## Regras

1. **Quase tudo neutro.** Fundo e texto ocupam a maior parte da página. Se tudo tem cor, nada chama atenção.
2. **Significado fixo.** Não use vermelho pra enfeitar, nem mude o significado de um caderno pro outro.
3. **Cor nunca sozinha.** Toda caixa tem símbolo e nome. Cerca de 1 em cada 12 homens tem daltonismo, e vermelho com verde é a confusão mais comum.
4. **Contraste mínimo** de 4,5:1 no texto e 3:1 em linhas de gráfico (WCAG). As cores atuais passam nos dois temas.
5. **Texto longo em tinta escura.** A cor fica no rótulo, na borda e num fundo bem claro.
6. **Em gráficos,** até 4 séries, com nome na própria linha e tracejado diferente. Use `var(--azul)`, `var(--verm)` etc., pra funcionar nos dois temas.

## Por que essa combinação

- Azul, vermelho, verde e amarelo ficam bem separados no círculo cromático, então são fáceis de distinguir de relance.
- As três canetas de texto têm claridade parecida, e nenhuma pesa mais que a outra. O amarelo é claro demais pra texto, por isso é fundo.
- Os fundos das caixas são a própria caneta misturada ao papel. A família de cor se mantém sem competir com o texto.

## O que a pesquisa diz

- **Texto escuro em fundo claro** lê melhor: Piepenbrock et al. (2014) acharam revisão de texto melhor e pupilas menores, o que dá imagem mais nítida. Por isso o padrão é claro. O tema escuro existe por conforto, e a escolha é da pessoa.
- **Sinalizar o essencial** tende a ajudar, mas os resultados variam entre estudos.
- **"Vermelho deixa mais atento, azul mais criativo"** não se sustenta: Mehta e Zhu (2009) publicaram isso, e a replicação direta de Steele (2013), com mais que o triplo de participantes, não encontrou o efeito. O vermelho marca pegadinha por convenção, já que todos leem vermelho como alerta. Não diga que uma cor melhora a memória ou a nota.

## Trocar a paleta

Mude só as variáveis no topo de `assets/caderno.css`, nos dois temas. Mantenha os quatro significados e confira o contraste sobre o fundo da caixa, não só sobre o branco.

Fontes: Piepenbrock et al. 2014, doi 10.1080/00140139.2014.948496 · Steele 2013, doi 10.3758/s13423-013-0548-3 · WCAG 2.2, critérios 1.4.1, 1.4.3 e 1.4.11
