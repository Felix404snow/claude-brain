---
name: cerebro
description: Registrar no Cérebro (~/Claude) o que foi feito, pensado e sugerido: diário, cards linkados (mudança, pensamento, ideia, sugestão, decisão, backup, restauração, tarefa), versões com título e backups. Use ao terminar qualquer tarefa que mudou arquivos, sistema, deploy ou config; ao começar num projeto sem NOTAS lidas; ou quando o usuário disser "anota", "salva isso", "lembra disso", "ideia", "o que fizemos", "o que mudou", "faz backup", "restaura".
---

# Cérebro (~/Claude)

**Projeto = assunto do trabalho**, não a pasta atual. Liste com `claude-brain projetos` e use o slug que combina; se nenhum servir, crie um (`claude-brain projeto`) com `pasta: <caminho>` no NOTAS.md. `claude-brain card` recusa projeto inexistente (de propósito). Card no lugar errado: `claude-brain mover <card.md> <projeto>`.

```
~/Claude/projetos/<projeto>/NOTAS.md    estado atual (o que é, stack, comandos, deploy, IDs, links)
~/Claude/projetos/<projeto>/DIARIO.md   histórico curto por dia
~/Claude/projetos/<projeto>/cards/*.md  cards com frontmatter (tipo, titulo, data, tags)
~/Claude/conhecimento/                  saber geral (projeto "geral" no comando card)
~/Claude/chats/                         gerado, NÃO editar
```

## Comandos (baratos, use-os em vez de escrever arquivos à mão)
```bash
claude-brain projetos                                        # ver os que existem ANTES de criar card
claude-brain projeto "<Nome>" "<descrição curta>"
printf '%s\n' "<texto em markdown>" | claude-brain card <projeto|geral> <tipo> "<Título>" --tags a,b --link "Outro card"
claude-brain snapshot "<o que mudou, em poucas palavras>"     # versiona tudo que mudou
claude-brain backup "<nome>"                                  # backup completo do cofre
claude-brain mudancas 20                                      # ver o que mudou recentemente
```
Tipos: `nota pensamento ideia sugestao decisao mudanca backup restauracao tarefa contexto`.

**contexto** = conhecimento reutilizável de um tópico (como subir/deploy, estilo, logo, cores, comandos, config, contas).
Cores sempre como `` `#rrggbb` `` e imagens/logos como caminho completo entre crases (`` `~/Imagens/logo.png` ``): o Brain mostra a paleta e as imagens.
Tópico vai em `--tags` (ex.: `--tags deploy` ou `--tags cores,estilo`). Aparecem na aba **Contextos** do Brain.
Antes de criar, procure um contexto do mesmo tópico (`grep -ril "tipo: contexto" ~/Claude/projetos/<p>/cards | xargs grep -l "<topico>"`) e **atualize-o** em vez de duplicar.

**Fluxo de ideias** (ideia/sugestao/tarefa têm `status`): pendente → estudando → estudada → aprovada → fazendo → feita | recusada.
O usuário aprova pelo Brain, que abre o Claude com o pedido. Ao terminar: `claude-brain status <caminho-do-card> feita` (ou `estudada` ao só estudar).
Ideias que você sugerir nascem `pendente`: NÃO as implemente sem o usuário aprovar.

## Ao terminar uma tarefa (ordem)
1. **DIARIO.md** — acrescente (agrupando por `## AAAA-MM-DD`): `- **<o que>:** <resumo>. Por quê: <motivo>.`
2. **Card `mudanca`** — título = o que mudou; texto: arquivos/comandos afetados, como desfazer.
3. **Card `pensamento`** — o raciocínio: problema, hipóteses, por que esta solução. 3–8 linhas. `--link` para o card de mudança.
4. Se aplicável: `ideia`/`sugestao` (melhorias que notou, com prós/contras), `decisao` (escolha entre opções), `tarefa` (pendências, use `- [ ]`), `backup`/`restauracao` (o que, onde está a cópia, como restaurar).
5. **contexto** — se aprendeu/decidiu algo reutilizável (como fazer deploy, paleta de cores, estilo, logo), crie/atualize o card do tópico.
6. **NOTAS.md** — só se algo duradouro mudou (comando, ID de app, domínio, stack). Mantenha ≤ 60 linhas.
7. `claude-brain snapshot "<título>"`.

## Boas práticas
- Títulos curtos e únicos; links `[[Título exato]]` (case/acento não importam).
- Não registre tarefas triviais nem perguntas sem mudança.
- Erros resolvidos valem ouro: card `nota` com causa + solução (evita gastar tokens de novo).
- Nunca escreva valores de chaves; só o nome (ex.: `segredo` squarecloud/SQUARECLOUD_API_KEY).
- Ler: `NOTAS.md` primeiro; cards só por busca (`grep -ril "<termo>" ~/Claude/projetos/<p>/cards | head`); diário com `tail -40`.
- Restaurar uma versão: o usuário faz pelo Claude Brain (Mudanças → versão → Restaurar). Backup inteiro: aba Backups.
