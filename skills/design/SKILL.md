---
name: design
description: Fazer ou melhorar o visual de sites, páginas, apps, telas e componentes (HTML/CSS/React etc.) com aparência profissional. Use quando o usuário pedir "faz um site", "landing page", "deixa bonito", "melhora o visual", "tá feio", "muda as cores", "layout", "tema", "logo", "responsivo".
---

# Design

## 1. Antes de desenhar (economiza retrabalho)
- Veja se o projeto já tem estilo decidido: cards `contexto` com tags `cores`, `estilo`, `logo` (`grep -ril "tipo: contexto" ~/Claude/projetos/<p>/cards | xargs grep -li "cores\|estilo\|logo"`). Se tem, **siga**; não invente outro.
- Olhe o CSS que já existe e reutilize as variáveis e classes.
- Sem nada decidido e o pedido é aberto? Pergunte uma coisa só: o clima (ex.: escuro e gamer, claro e limpo, colorido e divertido). O resto você decide.

## 2. Decida o sistema antes dos detalhes
Defina tudo como variáveis CSS no topo e use só elas:
- **Cores:** 1 fundo, 1 superfície (cards), 1 texto, 1 texto fraco, 1 cor de destaque, e verde/vermelho para estados. Cinzas levemente puxados para a cor de destaque, nunca cinza puro. Fundo escuro: nunca `#000`; texto: nunca `#fff` puro.
- **Tipografia:** 1 família (2 no máximo). Escala fixa: 13 / 15 / 18 / 24 / 32 / 48px. Peso forte só em títulos. Linha de texto com 1.5 de altura e no máximo ~70 caracteres de largura.
- **Espaço:** múltiplos de 4 (4, 8, 12, 16, 24, 32, 48, 64). Na dúvida, mais espaço.
- **Forma:** um raio de canto para tudo (ex.: 10px) e um estilo de borda ou sombra, não os dois misturados.

## 3. O que faz parecer profissional
- **Hierarquia:** em cada tela, uma coisa mais importante (maior, mais contraste). O resto recua.
- **Alinhamento:** tudo numa grade; bordas alinhadas com bordas.
- **Contraste:** texto legível sobre o fundo (mínimo 4.5:1). Texto fraco ainda precisa dar para ler.
- **Estados:** todo botão e link tem hover, foco visível, desativado e carregando.
- **Vazio e erro:** desenhe a tela sem dados e a tela com erro, não só a tela cheia.
- **Celular primeiro:** funcione em 360px de largura; áreas de toque com pelo menos 44px.
- **Movimento:** transições curtas (150–200ms) só onde ajudam; respeite `prefers-reduced-motion`.

## 4. Evite a cara de "feito por IA"
- Degradê roxo-azul em tudo, emoji como ícone, sombra forte em todo card, tudo centralizado, três cards iguais com ícone em cima.
- Texto genérico ("Bem-vindo à nossa plataforma inovadora"). Escreva o que o produto faz, com as palavras do usuário.
- Ícones: um conjunto só (SVG de traço), mesmo tamanho e espessura.

## 5. Confira
- Abra no navegador e olhe de verdade (largura de celular e de PC). Não declare pronto sem ver.
- Passe com Tab: dá para usar só no teclado? Imagens têm `alt`?

## 6. Guarde a decisão
Ao definir ou mudar cores, fontes, logo ou estilo, crie/atualize um card `contexto` com `--tags cores,estilo`:
cores como `` `#rrggbb` `` e imagens como caminho entre crases. O Brain mostra a paleta e a galeria, e na próxima conversa ninguém precisa decidir de novo.
