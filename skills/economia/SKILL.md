---
name: economia
description: Gastar menos tokens em tarefas longas ou pesadas. Use antes de explorar um projeto grande, ler muitos arquivos, rodar comandos com saída longa, ou quando o usuário disser "economiza", "gasta menos", "tá caro", "acabou o limite", "contexto cheio".
---

# Economia de tokens

Tudo que entra na conversa é pago de novo a cada mensagem. A regra é uma só: **só traga para a conversa o que vai usar**.

## Antes de começar
1. Leia `~/Claude/projetos/<projeto>/NOTAS.md` e os cards `contexto` do tópico. Se a resposta está lá, não explore o código de novo.
2. Procure se o problema já foi resolvido: `grep -ril "<termo>" ~/Claude/projetos/<p>/cards | head`.
3. Pedido vago e tarefa grande? Faça **uma** pergunta curta antes de sair lendo.

## Ler
- Ache antes de abrir: `grep -n "<termo>" arquivo` e leia só o trecho (`offset`/`limit`).
- Não abra o arquivo inteiro para mudar uma linha. Não releia o que já leu nem o que acabou de editar.
- Nunca leia: `node_modules`, `dist`, `build`, `.git`, arquivos minificados, lockfiles, imagens grandes, logs inteiros.
- Estrutura do projeto: `ls` e `git ls-files | head -50` bastam; não use `find` sem filtro nem `tree` completo.

## Comandos
- Corte a saída: `| tail -20`, `| head -30`, `| grep -i erro`, `--quiet`, `-q`, `--oneline`.
- Junte passos independentes num comando só (`a && b && c`) em vez de uma chamada para cada.
- Teste só o que mudou (um arquivo, um teste), não a suíte inteira a cada passo.
- Erro longo: leia as últimas linhas primeiro; quase sempre a causa está lá.

## Escrever
- Edite o trecho (substituição exata); não reescreva o arquivo inteiro.
- Não crie arquivos de plano, resumo ou relatório que ninguém pediu.
- Resposta curta: o que mudou e o que falta. Sem repetir o código que já está no arquivo.

## Busca grande
Varredura em muitos arquivos vai para um subagente de busca (Explore): volta só a conclusão, e os arquivos lidos não ficam na conversa principal. Para 1 ou 2 arquivos conhecidos, faça direto: o subagente custaria mais.

## Guardar para não pagar de novo
- Descobriu como algo funciona (deploy, comando, estrutura, causa de um erro)? Card `contexto` ou `nota` curto. Na próxima conversa custa 10 linhas em vez de uma exploração.
- `NOTAS.md` sempre atual e com até 60 linhas: é o arquivo mais barato e mais útil do projeto.

## Dicas para dar ao usuário (quando fizer sentido, uma vez)
- `/clear` ao trocar de assunto: conversa nova não carrega a antiga.
- `/compact` quando a conversa ficou longa mas ainda precisa continuar.
- Pedir várias coisas pequenas na mesma mensagem sai mais barato que uma por vez.

## Não economize nisto
Conferir se funcionou, backup antes de apagar, ler o trecho antes de editar. Um erro refeito custa mais que a checagem.
