# Brand Brain Skills

[English](../README.md)

**Skills gratuitas do Claude que fazem a IA escrever, projetar e construir como a *sua* marca, não como um robô.**

A maioria das pessoas reexplica a própria marca para a IA em cada conversa: o tom, as cores, as palavras que nunca usa, como quer que as coisas sejam feitas. Estas skills resolvem isso. Você preenche um arquivo **Brand Brain** uma única vez (ou deixa o Claude entrevistar você), e cada skill lê esse arquivo antes de escrever uma legenda, projetar um carrossel ou planejar um aplicativo.

Criado por **Sufficient Grace (Aladetuyi Mayowa)**, um fundador de Lagos, a partir do sistema exato que ele usa para tocar os próprios negócios. Gratuito e de código aberto sob a licença MIT.

---

## As skills

| Skill | O que ela faz |
|---|---|
| **brand-brain** | Guarda a identidade, a voz, os visuais e as regras da sua marca. Entrevista você para preenchê-lo se estiver vazio. Todas as outras skills o leem primeiro. |
| **brand-voice** | Escreve legendas, posts, roteiros e mensagens de transmissão na *sua* voz e depois faz uma revisão por quatro lentes (estratégia, psicologia, confiança e risco de longo prazo para a marca) antes de entregar qualquer coisa. |
| **carousel-engine** | Constrói carrosséis editoriais premium na sua marca a partir de um único arquivo HTML e exporta cada slide como JPEG em alta resolução, mais um ZIP. |
| **app-builder** | Para fundadores não técnicos: transforma uma ideia de aplicativo num plano completo (PRD → TRD → Fluxo do App → UI/UX → Esquema do Backend → Plano de Implementação) e orienta a configuração do servidor um passo de cada vez, em linguagem simples. |

---

## Instalação (sem precisar programar)

### Aplicativo do Claude (claude.ai, desktop ou celular)
1. Vá até a [versão mais recente](../../../releases/latest) e baixe os arquivos `.skill` (ou baixe este repositório como ZIP e execute `python3 tools/build.py`).
2. No Claude, abra **Settings → Capabilities → Skills** e envie cada arquivo `.skill`. *(Os nomes dos menus podem mudar; procure por "Skills".)*
3. Comece uma nova conversa e diga: **"Set up my brand brain."** O Claude vai entrevistar você e preenchê-lo.
4. Baixe o brand brain preenchido que o Claude entregar, coloque-o em `skills/brand-brain/references/brand-brain.md`, reconstrua e reenvie o **brand-brain** para que ele se lembre de você permanentemente.

### Claude Code
```bash
git clone https://github.com/Yomigold/brand-brain-skills.git
cp -r brand-brain-skills/skills/* ~/.claude/skills/
```
Depois edite `~/.claude/skills/brand-brain/references/brand-brain.md`, ou peça ao Claude para "set up my brand brain".

---

## Experimente

> "Set up my brand brain."
>
> "Write tomorrow's Instagram caption about why cheap customers cost the most."
>
> "Turn this script into a carousel." *(cole o seu roteiro)*
>
> "I have an app idea: a booking app for hairstylists in Lagos."

---

## Veja um exemplo real

[`examples/sufficient-grace/brand-brain.md`](../examples/sufficient-grace/brand-brain.md) é um brand brain completo e real: identidade, regras de voz, estrutura de conteúdo, paleta de cores, sistema de carrossel e regras de negócio. Use-o como guia para preencher o seu.

---

## Estrutura do repositório

```text
skills/
  brand-brain/       SKILL.md + references/brand-brain.md (sua marca mora aqui)
  brand-voice/       SKILL.md
  carousel-engine/   SKILL.md + templates/carousel-template.html + scripts/export_slides.py
  app-builder/       SKILL.md
examples/            brand brains preenchidos
tools/build.py       valida cada skill e empacota dist/*.skill
```

## Construir e validar

```bash
python3 tools/build.py          # validar + criar dist/*.skill
python3 tools/build.py --check  # apenas validar
```

A construção falha se uma skill estiver mal formatada ou se detectar algo que pareça uma chave secreta ou IP de servidor, para que detalhes privados nunca escapem para uma skill pública.

---

## Contribuindo

Todos são bem-vindos, especialmente criadores, fundadores e desenvolvedores de toda a África. Adicione uma nova skill, melhore um prompt, adicione um exemplo de brand brain ou traduza uma skill.
Comece pelo [CONTRIBUTING.md](../CONTRIBUTING.md) e pelas [good first issues](../GOOD_FIRST_ISSUES.md).

## Licença

MIT © Sufficient Grace Aladetuyi

*Sufficient Grace | Structure First. Scale Second.*
