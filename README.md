# google-free — a GPU do Colab que já vem no seu plano, usada pelo seu agente

[![Seu plano já tem GPU](guia/assets/banner.jpg)](https://inematds.github.io/google-free/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Quem assina o plano Google AI (AI Pro ou Ultra) recebe todo mês unidades do Google Colab para usar uma GPU (placa de vídeo) na nuvem, sem pagar nada a mais. O Colab também tem um nível grátis, com limites. Este kit liga o seu agente de IA (Claude Code ou Gemini CLI) ao Colab pelo conector oficial do Google e traz três trabalhos pesados testados: um modelo de IA aberto e privado, um render do Blender e uma transcrição em lote. Você precisa da conta Google e de uma aba do Colab aberta; não precisa programar.

- 📖 **Guia (landing + como começar):** https://inematds.github.io/google-free/guia/
- 🛠️ **Construir do zero (playbook):** [PLAYBOOK.md](PLAYBOOK.md)
- 🎬 Vídeo: em produção.

## Para começar, cole este pedido na sua IA

Abra o Claude Code ou o Gemini CLI numa pasta e cole:

```text
Leia o repositório https://github.com/inematds/google-free (o README e a pasta casos). Depois me pergunte qual trabalho pesado eu quero rodar na GPU do Google Colab (modelo de IA aberto, render do Blender, transcrição de uma pasta de áudios ou outro) e me explique em linguagem simples o que vai acontecer e quanto das minhas unidades do plano isso deve gastar. Não instale nem mude nada antes do meu sim. Com o meu sim: configure o Colab MCP oficial do Google (github.com/googlecolab/colab-mcp) neste agente, me peça para abrir um caderno do Colab com GPU no navegador, rode o caso escolhido a partir dos programas do kit, adapte para os meus arquivos, salve o resultado onde eu não perca (baixar ou Google Drive) e me lembre de desligar o ambiente no fim.
```

## Os três casos (medidos em 07/12/2026, conta Colab Pro)

| Caso | Programa | Medido |
|---|---|---|
| Modelo aberto privado (Ollama + qwen2.5:14b) | `casos/caso1_modelo_aberto.py` | T4: 17,7 tokens/s, 9,2 GB de VRAM, download de ~102 s |
| Render do Blender na GPU (Cycles) | `casos/caso2_blender.py` | T4: 48 quadros 1280x720, 64 amostras, 21,3 s/quadro · L4: 24 quadros, 32 amostras, 3,9 s/quadro |
| Transcrição em lote (Whisper large-v3) | `casos/caso3_transcrever.py` | L4: 16,8 s de áudio em 2,7 s, modelo carregado em 3,5 s |

**Custo medido:** os três casos, com erros e repetições, gastaram 1,25 das 600 unidades da conta (T4 ~1,32 unidade/h, L4 ~2,73/h no painel; a taxa muda com a procura). O Google não publica a taxa de cada placa.

## Quanto custa

O guia e o kit são gratuitos. A GPU gasta as unidades do Colab que vêm no plano Google AI Pro ou Ultra; há também o Colab grátis, com limites. Você ainda precisa de um agente de IA, que gasta o limite do seu plano. Confira o preço dos planos no site oficial.

- **🧠 IA:** O agente explica o trabalho, liga o Colab, roda o caso e adapta aos seus arquivos. Isso gasta o limite do plano do agente.
- **⚙️ Programa, sem IA:** O conector e a conferência rodam no seu computador. Os três casos rodam na máquina do Colab, com programas abertos e sem cobrança por resposta de IA.
- **🔌 Serviço externo:** Google Colab: gasta unidades do plano enquanto a GPU está ligada. A taxa muda com a placa e a procura. O nível grátis tem limites.

## O que vem no kit

Este kit serve para rodar trabalho pesado de IA na placa de vídeo do Google Colab, com a ajuda do seu agente e sem comprar equipamento. Para isso, você recebe:

**Os três trabalhos prontos**

- **[Modelo de IA aberto e privado](casos/caso1_modelo_aberto.py)**: instala um modelo aberto na máquina do Colab, faz uma pergunta de teste e mede a velocidade da resposta.
- **[Render do Blender](casos/caso2_blender.py)**: monta uma cafeteria 3D de exemplo, desenha os quadros na placa de vídeo e junta tudo num vídeo curto.
- **[Transcrição em lote](casos/caso3_transcrever.py)**: lê uma pasta de áudios ou vídeos em português e cria uma legenda com tempos para cada arquivo.

**O que vem junto**

- **[Playbook passo a passo](PLAYBOOK.md)**: mostra como ligar o agente ao Colab, abrir a placa de vídeo, rodar um caso, guardar o resultado e desligar.
- **[Pedido pronto para o agente](PLAYBOOK.md)**: orienta o agente a rodar o caso escolhido, explicar o resultado e lembrar você de desligar o ambiente.
- **[Tabela de erros reais](PLAYBOOK.md)**: explica a causa e a correção de cinco problemas vistos nos testes, como placa esgotada e vídeo perdido.
- **[Conferência do kit](tools/conferir.sh)**: confere no seu computador, com Python 3, se os três programas têm erro de escrita e se falta alguma página.

---

## O processo, do início ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Pegar o kit | `git clone https://github.com/inematds/google-free` | 🧠 você |
| 2 | Conferir os programas | `bash tools/conferir.sh` → `conferir: ok` | ⚙️ script |
| 3 | Ligar o conector no agente | `claude mcp add --scope project colab-mcp -- uvx git+https://github.com/googlecolab/colab-mcp` | 🧠 você |
| 4 | Abrir o Colab com GPU | Ambiente de execução → Alterar o tipo → GPU (T4/L4) | 🧠 você |
| 5 | Rodar o caso | o agente conecta (`open_colab_browser_connection`) e roda `!wget … casos/<caso>.py && python caso.py` | 🤖 agente |
| 6 | Guardar e desligar | `files.download(...)` → Desconectar e excluir ambiente | 🧠 você |

O passo a passo completo, com a conferência de cada passo, está no [PLAYBOOK.md](PLAYBOOK.md).

## Instalação técnica

**Pré-requisitos:** conta Google com plano AI Pro/Ultra (ou Colab grátis), navegador com o Colab logado, [`uv`](https://docs.astral.sh/uv/) (`pip install uv`), Claude Code ou Gemini CLI.

**Colab MCP no Gemini CLI** (`~/.gemini/settings.json`, em `"mcpServers"`), conforme o README oficial:

```json
"colab-mcp": { "command": "uvx", "args": ["git+https://github.com/googlecolab/colab-mcp"], "timeout": 30000 }
```

O conector roda no seu computador, abre um WebSocket local que só aceita o Colab e precisa da aba do Colab aberta: não trabalha em segundo plano.

**Rodar um caso direto no Colab, sem agente** (uma célula):

```
!wget -q -O caso.py https://raw.githubusercontent.com/inematds/google-free/main/casos/caso1_modelo_aberto.py && python caso.py
```

Argumentos: `caso3 [entrada=/content/entrada] [saida=/content/prontos] [modelo=large-v3]` · `caso2 [quadros=48] [amostras=64]` · `caso1 [modelo=qwen2.5:14b]`. Cada caso imprime, na última linha, um JSON com o resultado.

**Arquivos:**

| Arquivo | Para quê |
|---|---|
| `casos/caso3_transcrever.py` | pasta de áudios/vídeos → `.srt`; sem arquivos, gera 3 falas de teste (espeak-ng). Decodifica com ffmpeg e instala o cuBLAS/cuDNN do CUDA 12 (o Colab de dez/2026 traz outro CUDA) |
| `casos/caso2_blender.py` | baixa o Blender 4.2.3, monta a cafeteria por código, renderiza com Cycles (OPTIX/CUDA) e junta em `/content/render/cafe.mp4` |
| `casos/caso1_modelo_aberto.py` | instala o Ollama, baixa o modelo e mede tokens/s pela API local |
| `tools/conferir.sh` | suíte local: compila os casos, confere README/PLAYBOOK/guia, imagens e placeholders |
| `guia/` | a página landing + guia (PT, `en/`, `es/`) |

**Testes:** `bash tools/conferir.sh` cobre: os três programas compilam e imprimem o JSON de resultado; os 3 READMEs, o PLAYBOOK e o guia nos 3 idiomas existem; nenhuma imagem do guia falta; nenhum placeholder solto. A GPU só se testa no Colab (números acima).

**Cuidados:** o disco do Colab some quando a sessão fecha (baixe antes); a placa escolhida pode esgotar (troque T4 ↔ L4); desligue o ambiente no fim para parar de gastar unidade.

## Licença

MIT ([LICENSE](LICENSE)). Os programas baixam, dentro do Colab, software de terceiros com licenças próprias (Ollama, Blender, faster-whisper, modelos abertos).
