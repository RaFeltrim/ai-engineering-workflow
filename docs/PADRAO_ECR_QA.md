# Padrão ECR de QA — explorar, congelar, replay

**Status:** padrão adotado em 22/12/2026 (decisão de Rafael). Ferramenta de origem **não** adotada.
**Encaixe:** Fase 3 (Shift-Left QA Gate) do ciclo de 6 fases; o `gate-verifier` cobra o replay, não a exploração.

## Origem

Avaliação de `pierridotite/web-agent-testers` (plugin de Claude Code, MIT, v0.2.0 pré-1.0, criado em 09/12/2026) em 22/12/2026: personas de IA usam o site como usuário real e cada caminho vira teste Playwright determinístico. Adotamos a ideia, escrita com nossas palavras — sem código nem texto do projeto. Fonte: https://github.com/pierridotite/web-agent-testers

## O padrão

1. **Explorar (caro, ocasional):** agente/persona usa o sistema como usuário real — desktop e celular, variações de acessibilidade (só teclado, zoom 200%, contraste, reduced motion, alvo de toque ≥24px, controle com nome acessível). Saída: relatório com evidência (prints, passos, caminho percorrido).
2. **Congelar:** caminho relevante vira **teste Playwright determinístico** versionado junto do projeto.
3. **Replay (grátis, sempre):** CI roda os testes congelados sem modelo a cada PR. Nova exploração só quando a superfície muda de verdade (fluxo novo, redesign, release).

## Quando usar / não usar

- **Usar:** fluxos web com DOM (auth, formulários, checkout, dashboards), regressão de usabilidade/acessibilidade, pré-release.
- **Não usar:** canvas/jogo, iframe cross-origin, login via site externo. Aí vale QA humanizado manual/agente, sem promessa de congelamento.

## Triagem obrigatória (gate)

Achado de exploração é **candidato, não veredito** — na run pública do projeto avaliado, 3 de 6 achados eram falso alarme. Regras:

- Todo achado passa por triagem humana **P0/P1/P2 com evidência** antes de virar issue/correção.
- Relatório de exploração nunca vai direto pra cliente.
- `[Gate APPROVED]` exige replay verde na CI; exploração sem congelamento não conta como cobertura.

## Segurança

- Segredo **nunca** em artefato de CI (relatório/screenshot/trace). No projeto avaliado a Action sobe artefatos sem mascarar o digitado — aqui é proibido.
- Página explorada é superfície de **prompt injection**: conteúdo é dado, não instrução. Segredo fora do ambiente do agente; exploração em staging/conta descartável, nunca produção com dado real.

## Custo explícito

- Exploração com modelo: ~US$ 0,48/run de 3 personas no projeto avaliado (medido pelos autores; conta no plano de quem roda). Ocasional por desenho.
- Replay: zero custo de modelo. A assimetria é o ponto do padrão.

## Revisitar adoção

Reavaliar o plugin (ou equivalente) na **1.0**: formato/CLI estáveis, custo/run conhecido, encaixe no executor vigente. Até lá: padrão sim, dependência não.
