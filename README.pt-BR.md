# RB Web Design

[English](README.md) · [Notas da versão](docs/release.md) · [Referências](docs/references.md)

**Guia independente mais recente para chat: [RC32](https://github.com/rafaelbourim/rb-web-design-skill/releases/tag/v0.11.0-rc.32).** Anexe o Markdown a um chat normal junto com o briefing. A [RC30](https://github.com/rafaelbourim/rb-web-design-skill/blob/preview/0.11.0/previews/0.11.0/RB-Web-Design-for-Chat-0.11.0-rc.30.md) continua como a referência validada anteriormente; veja o [histórico RC1–RC32](https://github.com/rafaelbourim/rb-web-design-skill/tree/preview/0.11.0/previews/0.11.0). A [versão instalável 0.10.0](https://github.com/rafaelbourim/rb-web-design-skill/releases/tag/v0.10.0) continua separada.

A RB Web Design orienta uma IA a criar e revisar interfaces web. A estrutura parte do que a pessoa precisa fazer. O resultado é conferido no navegador, tanto pelo visual quanto pelo funcionamento.

## O que a skill cobre

- **Direção de arte:** hierarquia, tipografia, composição, cor e o uso de referências sem copiar a identidade delas.
- **Refinamento de interfaces:** compara a versão nova com a aprovada, no mesmo tamanho e estado, e preserva o que já funciona.
- **Fluxos de produto:** testa escolha, revisão, edição e recuperação, incluindo telas estreitas e navegação por teclado.
- **Animação e mídia:** confere enquadramento, interrupção, retorno, movimento reduzido e alternativa sem animação.
- **Revisão de entrega:** identifica o que foi testado e o que continua pendente. A skill não publica sites.

## Como usar

Os arquivos ficam em [Releases](../../releases). A skill não exige chave de API nem conta de serviço própria.

| Onde | Passo a passo |
| --- | --- |
| **ChatGPT ou outro chat normal** | Anexe `RB-Web-Design-for-Chat-0.11.0-rc.32.md` junto com o briefing. Isso orienta a conversa, sem instalar nada. |
| **Codex local** | Extraia o ZIP da skill e copie a pasta inteira para `.agents/skills/rb-web-design/` dentro do projeto. Use `$rb-web-design` ou mencione a skill pelo nome. Abra uma nova tarefa se ela não aparecer. |
| **Codex Cloud** | Versione essa pasta no repositório e na branch que a tarefa usa. Mencione a skill ao abrir a tarefa. Os arquivos do seu computador não são copiados automaticamente; para testes visuais, o ambiente precisa ter navegador. |
| **Claude Code** | Copie a pasta inteira para `.claude/skills/rb-web-design/` e chame `/rb-web-design`. |
| **Gemini CLI** | Coloque a pasta em `.agents/skills/rb-web-design/` ou `.gemini/skills/rb-web-design/`. Confira com `/skills list` e use o nome na solicitação. |
| **Ambiente com importação de plugins** | Importe o ZIP de plugin onde houver suporte a pacotes personalizados. O projeto não está em um catálogo oficial, e anexar o ZIP num chat não instala o plugin. |

Exemplo de pedido:

> Use a RB Web Design neste fluxo. Mantenha o cabeçalho e a tipografia aprovados. Permita escolher, revisar e alterar o horário. Teste uma escolha não padrão em tela estreita e por teclado. Diga o que não conseguiu verificar.

Veja o [exemplo de retirada na biblioteca](examples/library-pickup/README.md). As instruções, os testes e os comandos para empacotar ficam no [README em inglês](README.md). A publicação no GitHub não inclui uma licença de redistribuição de código aberto.
