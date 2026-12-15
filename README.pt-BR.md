# RB Web Design

[English](README.md) · [Releases](../../releases) · [Referências](docs/references.md)

**Uma skill de web design para agentes de IA que se recusa a entregar página genérica.**

A RB Web Design parte da decisão de quem visita, dá um ponto de vista visual à página, mantém a ação principal impossível de ignorar e prova a tarefa inteira no navegador — inclusive numa tela estreita de celular.

Eu desenvolvi a skill ao longo de 32 iterações até agora porque via sempre a mesma divisão: páginas bonitas que escondiam a ação e páginas funcionais que poderiam pertencer a qualquer negócio. Esta skill é a minha tentativa de fazer um agente cuidar das duas coisas ao mesmo tempo.

Ela está em aprimoramento constante. Cada site real, crítica e refinamento vira material para a próxima versão. A meta é continuar lapidando até chegar ao ponto em que não reste melhoria significativa para fazer — e, até lá, nenhuma versão é tratada como definitiva.

![Abertura desktop do exemplo fictício de retirada na biblioteca Juniper](examples/library-pickup/opening-1440.png)

<p align="center">
  <img src="examples/library-pickup/changed-320.png" alt="O mesmo fluxo fictício de retirada na biblioteca em 320 pixels, depois de trocar unidade e horário" width="320">
</p>

*Exemplo fictício, criado para testar o fluxo. Não é site de cliente e nada é reservado ou enviado.*

## Teste em um minuto

### Num chat comum

Baixe o guia Markdown independente mais recente em [Releases](../../releases), anexe ao chat e envie seu briefing. Nada é instalado.

> Use a RB Web Design numa página curta para uma clínica odontológica. Coloque a escolha do tratamento e o pedido pelo WhatsApp onde sejam fáceis de ver e tocar. Mantenha três ou quatro telas. Teste uma escolha não padrão em largura de celular e diga o que não conseguiu verificar.

### Num agente com suporte a skills

Baixe o ZIP instalável em [Releases](../../releases), extraia e copie a pasta completa `rb-web-design/` para o diretório de skills do seu ambiente:

| Ambiente | Local no projeto | Como chamar |
| --- | --- | --- |
| Codex | `.agents/skills/rb-web-design/` | `$rb-web-design` |
| Claude Code | `.claude/skills/rb-web-design/` | `/rb-web-design` |
| Gemini CLI | `.agents/skills/rb-web-design/` ou `.gemini/skills/rb-web-design/` | Mencione a skill no pedido |

Em tarefas na nuvem, versione a pasta da skill no repositório e na branch que a tarefa usa. Os arquivos do seu computador não são sincronizados automaticamente. Testes no navegador exigem um navegador no ambiente da tarefa.

A skill em si não exige chave de API nem conta de serviço própria.

## Os três gates

### 1. Teste do transplante

Troque nome, imagem e cor de destaque por um negócio sem relação. Se a primeira tela continuar funcionando exatamente do mesmo jeito, ela ainda está genérica. Mude assunto, enquadramento ou interação até a página depender do negócio real.

### 2. A decisão não é nota de rodapé

Quando a página pede para escolher, reservar, pedir orçamento ou enviar mensagem, essa escolha precisa estar onde pode ser vista e usada. Grande, rotulada e fácil de tocar. Repetida nos pontos de decisão. Nunca empacotada no rodapé para a pessoa caçar.

### 3. Prova, não screenshot bonito

Conclua a tarefa de quem visita no ponto de entrada real. Teste escolha não padrão, edição, confirmação, foco por teclado, movimento reduzido e rolagem horizontal em 320px, 390px e desktop quando aplicável. Diga com clareza o que não pôde ser verificado.

## Onde ela ajuda

- **Páginas novas:** decidir o que a pessoa vê e faz primeiro, antes de tipografia, cor, imagem ou motion.
- **Sites comerciais curtos:** começar com três a cinco telas e cortar o que não ajuda a decidir ou agir.
- **Refinamentos:** comparar com a versão aprovada no mesmo tamanho e estado, preservando o que já funciona.
- **Fluxos interativos:** tratar escolha, revisão, edição, erro e recuperação como estados reais.
- **Motion e mídia:** fazer o movimento explicar ordem, posição, estado ou evidência e voltar a atenção para a decisão.
- **Trabalho guiado por referência:** transferir julgamento sem copiar identidade, layout, imagens ou código.

## Como funciona

1. **Contrato.** Nomear quem visita, qual decisão precisa tomar, quais fatos reais sustentam a oferta e qual resultado pode ser observado.
2. **Competição de estrutura.** Comparar a rota óbvia com uma alternativa que mude o que aparece primeiro ou como o estado atravessa o fluxo.
3. **Direção da primeira tela.** Construir um recorte renderizado para desktop e celular antes de espalhar a linguagem pela página.
4. **Decisão em uso.** Manter a escolha viva durante revisão, edição e confirmação.
5. **Acabamento separado.** Depois que o layout funciona, corrigir tipografia, agrupamento, alinhamento óptico, bordas e estados visíveis.
6. **Prova.** Executar a tarefa, medir rolagem horizontal e rotular evidência ausente com honestidade.

A fonte instalável fica em [`rb-web-design/`](rb-web-design/). O arquivo principal é curto de propósito; as orientações detalhadas ficam em [`rb-web-design/references/`](rb-web-design/references/) e só entram quando a tarefa precisa.

## Exemplo e testes

O [exemplo de retirada na biblioteca Juniper](examples/library-pickup/README.md) é fictício e roda offline. Os testes no navegador cobrem troca de unidade e horário, escolha indisponível, revisão, foco, alternativa sem JavaScript e larguras de 320px a 1440px. O toque foi emulado; Safari, Firefox, leitores de tela e celulares físicos não foram testados nesse exemplo.

A [rubrica de revisão visual](evals/visual-craft-rubric.md) é uma ferramenta para avaliar resultado. Não é um ranking publicado de modelos.

Para rodar os testes do repositório:

```sh
python -m unittest discover -s evals -v
node --test evals/scene-seek.test.mjs
python scripts/package.py out
```

Python 3.10+ e Node.js 20+ são usados no empacotamento e nos testes. Os helpers opcionais não rodam automaticamente na instalação e não certificam qualidade visual nem acessibilidade.

## Versões

Hoje a RB Web Design tem duas trilhas:

- **Guia independente para chat:** o candidato mais recente é o RC32, um único arquivo Markdown para chat comum.
- **Skill instalável:** a versão 0.10.0 é o pacote separado para ambientes de agente.

Candidatos a release servem para teste. Eles não são apresentados como versões estáveis nem como melhoria medida entre modelos. Veja [Releases](../../releases) e as [notas de versão](docs/release.md).

## Referências

O fluxo foi informado por textos, vídeos e padrões públicos listados em [Referências](docs/references.md). Nenhum código, preset, foto, arquivo de curso ou mídia de terceiros está incluído.

Ao trazer uma referência, template ou componente para um projeto, confira a licença e registre o que está sendo transferido: composição, ritmo, material ou comportamento. Não copie identidade, layout, imagens, textos ou código protegidos.

## Roadmap

- Mais exemplos pequenos e reproduzíveis em tipos diferentes de negócio.
- Testes públicos de antes e depois com o mesmo briefing e a mesma largura de tela.
- Caminhos de instalação mais claros conforme os ambientes de skills amadurecem.
- Exemplos da comunidade com permissão, contexto e capturas comparáveis.

## Contribuição

Issues com briefing concreto, largura de tela que falha, instrução confusa ou exemplo reproduzível são especialmente úteis. Não envie material de cliente, dados privados ou assets de terceiros sem permissão.

## Licença

A RB Web Design é de Rafael Bourim e está disponível sob a [licença MIT](LICENSE). Você pode usar, copiar, modificar e redistribuir, inclusive comercialmente, desde que mantenha os avisos de copyright e de licença.
