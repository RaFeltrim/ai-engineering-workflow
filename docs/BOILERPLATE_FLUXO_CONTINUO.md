# Boilerplate — Fluxo de desenvolvimento contínuo com agentes

Origem: Oficina de Cabos (21–22/12/2026). Reuso: Ponto da Esfiha e
projetos seguintes, adequando aos requisitos de cada sistema.

## 1. Papéis

- **Rafael (PO/stakeholder):** decide direção, prioridades e limites.
  Testa no aparelho real. Único que autoriza gasto, conta, publicação
  comercial e monetização ativa.
- **Musão (orquestrador):** transforma a decisão em versão do roadmap,
  delega a implementação, publica, dispara o QA, consolida, corrige
  P0/P1 e segue para a próxima versão sem pedir aprovação a cada etapa.
- **Agente implementador:** entrega uma versão completa por vez, com
  testes, evidências e documentação no mesmo commit. Não faz push nem
  release; isso é do orquestrador.
- **3 agentes de QA:** testam como usuário real, cada um com foco/persona
  distintos, anotando bugs por severidade (P0/P1/P2).

## 2. Loop contínuo (autorizado por Rafael)

```text
decisão do Rafael (direção + limites)
  → próxima versão do roadmap
  → implementar (lógica pura separada da apresentação)
  → testes automatizados + smoke + prova de layout
  → commit local com documentação completa
  → push para main
  → deploy confirmado servindo a versão nova
  → release com artefato anexado (APK/link/pacote)
  → 3 agentes de QA como usuário real
  → consolidar QA em docs/qa/
  → P0/P1? corrigir em versão curta e repetir o QA
  → sem P0/P1: próxima versão do roadmap
  → parar só em decisão do Rafael: gasto, conta, loja, monetização,
    publicação comercial ou mudança de direção
```

Regras do loop:

- Sem solicitar aprovação a cada etapa dentro dos limites combinados.
- Gasto sempre explícito antes de usar ou recomendar qualquer coisa paga.
- Nada publicado em loja/plataforma comercial sem ok explícito.
- Verificar estado real antes de afirmar que funciona (deploy servindo a
  versão, release publicada, saldo conferindo).
- Rotular dado real, simulado e projeção. Percentual nunca inventado.
- Causa raiz documentada ao corrigir bug sério: como foi encontrado,
  por que aconteceu, o que não fazer para repetir.

## 3. Versionamento e documentação (padrão USP APOO)

Toda entrega, no mesmo commit:

- README no padrão USP APOO (cabeçalho, badges, resumo, âncoras,
  Informações Gerais, Estrutura, Índice de Documentação, Como navegar,
  Autor).
- CHANGELOG.md (Keep a Changelog).
- docs/releases/vX.Y.Z.md com o que entrou, testes e artefato.
- ROADMAP.md vivo: versões entregues marcadas, próximas descritas.
- docs/qa/QA-VX-3-AGENTES.md consolidando cada rodada.
- AGENTS.md do repo com contexto, arquitetura, convenções, comandos e
  as regras permanentes do projeto.
- SemVer: funcionalidade nova sobe o minor; correção de QA sobe o patch.
- Tag e release a cada versão entregue para teste, com artefato anexado.
- Links relativos da documentação verificados.

## 4. Qualidade (diferencial do Rafael)

- Lógica pura separada da apresentação, testável sem interface.
- Toda regra nova entra com teste automatizado.
- Lote de casos gerados quando há geração procedural (solução garantida
  validada por verificador independente).
- Prova de layout nas resoluções reais (celular e desktop).
- QA humanizado: 3 agentes usando de verdade, focos distintos
  (funcionalidade nova, regressão, acessibilidade/persona).
- Severidade: P0 quebra o uso, P1 atrapalha de verdade, P2 é polimento.
  P0/P1 corrigidos antes da próxima etapa; P2 entra no backlog da
  versão seguinte.
- Agentes simultâneos dividindo o mesmo estado podem interferir entre
  si: ler resultados com esse contexto e confirmar isolado quando algo
  parecer vazamento entre modos.

## 5. Interface (TDAH)

- Limpa, uma coisa por vez, alvos grandes, contraste explícito.
- Cor nunca é o único sinal: letra, forma e texto acompanham.
- Estado sempre honesto: custo antes do clique, escopo antes da compra,
  recompensa detalhada por origem, nada prometido que não entrega.
- Rolagem por arrasto, roda e barra; conteúdo alcançável em qualquer
  altura de tela.

## 6. Persistência e dados

- Salvar em toda mudança e ao perder foco/fechar; nunca gravar antes de
  ler; escrita atômica.
- Mescla sem regressão entre instâncias/abas: progresso só avança,
  preferência vale a da última ação.
- Apagar de verdade: confirmação forte, sem ressurreição por cópia velha.
- Telemetria só com consentimento, campos filtrados, sem dado pessoal;
  dormente até decisão de ativar. Raridade percentual só com amostra
  real.

## 7. Monetização dormente (quando aplicável)

- Preparar sem gastar: interface isolada, modo de teste rotulado,
  documentos de privacidade/loja e checklist de ativação prontos.
- Ativar exige decisão e gasto explícitos do Rafael.

## 8. Adequação ao Ponto da Esfiha

Mesmo boilerplate, trocando o domínio:

| Oficina de Cabos | Ponto da Esfiha |
| --- | --- |
| Fases/bairros | Categorias/itens do cardápio |
| Mapa de fases | Cardápio mobile-first por categorias |
| Moedas/dicas/tesoura | Carrinho, adicionais, taxa por bairro |
| Desafio diário | Promoções do dia / status aberto-fechado |
| Loja de teste dormente | Pagamento Pix/cartão/troco na entrega |
| Anúncio recompensado de teste | Agente WhatsApp simulado com transferência |
| QA jogando no navegador | QA pedindo como cliente real no celular |
| Release com APK | Release com link da demo + pacote |
| v1.0 lançamento + análise de uso | Go-live da loja + análise de pedidos |

Requisitos que entram no AGENTS.md do projeto: preços/taxas/horários
reais só com fonte confirmada (demo marca ilustrativo), imagens com
procedência registrada, mensagem de pedido organizada para o WhatsApp,
status do pedido em etapas, transferência para atendente humano e
nenhuma automação não oficial de WhatsApp sem decisão do Rafael.

## 9. O que nunca muda

- Rafael decide; musão executa e verifica.
- Sem bajulação: risco, custo e alternativa sempre na mesa.
- Respostas diretas e econômicas; uma decisão por vez quando ele precisa
  escolher, com opções tocáveis.
- Segredos fora de chat, repo e memória; custódia de chaves é dele.
