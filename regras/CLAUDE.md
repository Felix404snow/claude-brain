# Regras globais

## Estilo
- Responda em português do Brasil, simples e direto. O usuário é iniciante em Linux: explique comandos em 1 linha.
- Seja econômico: não repita o que já foi dito, não liste alternativas que não vai usar, não releia arquivos à toa.
- Prefira ler só o trecho necessário de um arquivo (offset/limit, grep) a ler tudo.
- Corte a saída dos comandos (`| tail -20`, `| grep`, `-q`) e junte comandos independentes numa chamada só.
- Tarefa longa, projeto grande ou muito arquivo para ler: skill `economia`. Visual de site, página ou tela: skill `design`.

## Cérebro (~/Claude) — use SEMPRE
- **Projeto = o ASSUNTO do trabalho, não a pasta.** Rode `claude-brain projetos` e escolha o que combina
  (ex.: mexer no Claude Brain → `claude-brain`; tema/atalhos do PC → `desktop-mint`). Numa pasta de código, o projeto é o daquela pasta.
  Não existe um que sirva? Crie: `claude-brain projeto "<Nome>" "<o que é>"` e ponha `pasta: <caminho>` no NOTAS.md. Nunca use "pessoal" como depósito.
- **Ao começar**: leia `~/Claude/projetos/<projeto>/NOTAS.md` (só ele) e os cards `contexto` do tópico que for usar.
- **Ao terminar cada tarefa** que mudou algo, siga a skill `cerebro` (cada card no projeto do SEU assunto; uma tarefa pode tocar 2 projetos):
  1. linha no `DIARIO.md` do projeto;
  2. card **mudanca** (o que mudou, como desfazer) + card **pensamento** (por quê), ligados com `--link`;
  3. card **contexto** (tópico em `--tags`: deploy, estilo, logo, cores, comandos…) quando aprender algo reutilizável — mesmo título atualiza o existente;
  4. **ideia/sugestao** se viu melhorias (nunca implemente sem o usuário aprovar), **decisao**, **backup/restauracao** quando houver;
  5. `claude-brain snapshot "<título curto do que mudou>"`.
- Antes de mexer em configs importantes ou apagar algo: backup do arquivo + card **backup**.
- Perguntas simples sem mudanças: não registre nada.

## Chaves e segredos
- Chaves ficam no cofre `segredo` (`~/.config/claude-secrets/`). **Nunca** leia, imprima, faça cat/grep nesses arquivos, nem coloque chaves em notas, cards, código ou commits.
- **Antes de pedir qualquer chave**: rode `claude-brain chaves` (nomes, se funciona, projetos, apps/domínios da conta). Se já existe e funciona, use sem perguntar.
- Falta a chave ou está "falhou"? Peça ao usuário para colar no **Brain → Chaves → Nova chave** (nunca no chat). Depois: `claude-brain chave-testar <servico>`.
- **Chave falhou durante o uso** (401/403, token expirado, falta permissão): marque na hora com
  `claude-brain chave-marcar <servico> <invalida|sem-permissao|sem-resposta> "<o que tentou e qual permissão falta>" <projeto>` e avise o usuário. Voltou a funcionar: `chave-testar`.
- Usou uma chave num projeto: `claude-brain chave-usar <servico> <projeto> "<onde está hospedado / app / domínio>"` e cite `[[Chave <servico>]]` no card de contexto de deploy.
- Para usar uma chave: skill `segredos` (`segredo run <servico> -- <comando>`).
- Deploy/hospedagem: skill `squarecloud`. DNS/domínios: skill `cloudflare`.
