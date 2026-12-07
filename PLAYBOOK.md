# PLAYBOOK — da pasta vazia ao agente usando a GPU do Colab

**🇧🇷 Português** · [README](README.md) · [Guia](https://inematds.github.io/google-free/guia/)

## 1. O que você vai construir

Um agente no seu computador (Claude Code ou Gemini CLI) que liga um caderno do Google Colab aberto no navegador
e roda trabalho pesado na GPU da nuvem, pagando com as unidades do plano Google AI que você já tem.
No fim, três casos rodam de verdade: um modelo de IA aberto e privado, um render do Blender e uma transcrição em lote.

```
 você ──pedido──▶ agente (Claude Code / Gemini CLI)
                     │  MCP (plugue padrão de ferramentas)
                     ▼
              colab-mcp (roda no seu PC, via uvx)
                     │  WebSocket local, só aceita o Colab
                     ▼
        aba do Colab no navegador, logada ──▶ GPU do Google (T4 / L4 / A100)
                                                   │
                                   casos/*.py rodam aqui e imprimem um JSON
```

## 2. Antes de começar

| Precisa | Versão / detalhe |
|---|---|
| Conta Google com plano AI Pro (200 unidades/mês) ou Ultra (2.000) | Sem plano: o Colab grátis também tem GPU, com limites não publicados |
| Navegador com o Colab aberto e logado | o conector chega ao caderno pela aba |
| `uv` (gerenciador de pacotes Python) | testado com o `uvx` de `~/.local/bin` |
| Claude Code ou Gemini CLI | os dois são citados pelo Google como clientes do Colab MCP |
| Python 3 local | só para conferir os scripts (`py_compile`) |

**Custo medido (07/12/2026):** os três casos, com erros e repetições, gastaram 1,25 das 600 unidades da conta
(T4 ~1,32 unidade/h e L4 ~2,73/h no painel de Recursos; a taxa muda com a procura). O kit é grátis.

**Testado em:** Linux (Ubuntu), Colab Pro, GPUs T4 e L4, 07/12/2026. Os casos foram operados pelo Claude através
do navegador; o registro do Colab MCP no Claude Code foi conferido até o pedido de aprovação (passo 3).
A sessão completa pelo MCP não foi gravada aqui.

## 3. Árvore final

```
google-free/
├── casos/
│   ├── caso3_transcrever.py    # pasta de áudios → legendas .srt (Whisper large-v3 na GPU)
│   ├── caso2_blender.py        # cena de cafeteria por código → quadros → cafe.mp4 (Cycles na GPU)
│   └── caso1_modelo_aberto.py  # Ollama + qwen2.5:14b na GPU, mede tokens/s
├── tools/
│   ├── conferir.sh             # suíte local: compila os casos e confere README/guia
│   └── gerar-imagens.sh        # imagens do guia (Codex image_gen)
├── guia/                       # página landing + guia (PT, en/, es/)
├── .mcp.json                   # (você cria no passo 3) o conector do Colab para o Claude Code
├── PLAYBOOK.md · README.md · README.en.md · README.es.md
```

## 4. Passos

### Passo 1 — Pegar o kit
🧠 você
```bash
git clone https://github.com/inematds/google-free ~/projetos/google-free
cd ~/projetos/google-free
```
Conferência: `ls casos` → `caso1_modelo_aberto.py  caso2_blender.py  caso3_transcrever.py`

### Passo 2 — Conferir os programas
⚙️ script
```bash
bash tools/conferir.sh
```
Conferência: a última linha é `conferir: ok`.

### Passo 3 — Ligar o Colab MCP no agente
🧠 você · 🤖 agente

Instale o `uv` se faltar (`pip install uv`) e confira que o conector abre:
```bash
uvx git+https://github.com/googlecolab/colab-mcp --help
```
Conferência: aparece `usage: colab-mcp [-h] [-l LOG] [-p]`.

**Claude Code**, na pasta do kit (cria o `.mcp.json` só deste projeto):
```bash
claude mcp add --scope project colab-mcp -- uvx git+https://github.com/googlecolab/colab-mcp
claude mcp list
```
Conferência: `colab-mcp: uvx git+https://github.com/googlecolab/colab-mcp - ⏸ Pending approval`.
Abra `claude` na pasta e aprove o servidor quando ele perguntar (a aprovação é sua).

**Gemini CLI**: no `~/.gemini/settings.json`, dentro de `"mcpServers"`, a configuração do README oficial:
```json
"colab-mcp": {
  "command": "uvx",
  "args": ["git+https://github.com/googlecolab/colab-mcp"],
  "timeout": 30000
}
```

### Passo 4 — Abrir o Colab com GPU
🧠 você

1. Abra [colab.research.google.com](https://colab.research.google.com) logado na conta do plano e crie um caderno.
2. **Ambiente de execução → Alterar o tipo de ambiente → GPU** (T4 ou L4) → Salvar.
3. Deixe a aba aberta.

Conferência: o canto superior direito mostra **Conectado** e o nome da placa.

### Passo 5 — Pedir ao agente
🤖 agente. Prompt para colar no Claude Code ou no Gemini CLI, na pasta do kit:
```text
Use a ferramenta do Colab MCP para abrir a conexão com o caderno do Colab que está aberto no meu navegador.
Numa célula nova, rode: !nvidia-smi --query-gpu=name,memory.total --format=csv
Depois rode o caso escolhido numa célula, com a linha:
!wget -q -O caso.py https://raw.githubusercontent.com/inematds/google-free/main/casos/<ARQUIVO> && python caso.py
Leia a última linha (um JSON) e me diga o resultado em linguagem simples. Antes de terminar, baixe o resultado
(ou salve no meu Google Drive) e me lembre de desligar o ambiente.
```
O conector expõe a ferramenta `open_colab_browser_connection`; depois de conectada, as ferramentas do caderno aparecem.

Conferência por caso (última linha da célula):

| Caso | Linha | Saída esperada (medida) |
|---|---|---|
| Modelo aberto | `... caso1_modelo_aberto.py && python caso.py` | `{"caso": "modelo_aberto", ... "tokens_por_s": ...}` (T4: 17,7) |
| Blender | `... caso2_blender.py && python caso.py 24 32` | `{"caso": "blender", ... "s_por_quadro": ...}` (L4: 3,91 com 24 quadros/32 amostras; T4: 21,26 com 48/64) |
| Transcrição | `... caso3_transcrever.py && python caso.py` | `{"caso": "transcricao", "arquivos": 3, ...}` (L4: 16,8 s de áudio em 2,7 s) |

Argumentos: `caso3 [entrada] [saida] [modelo]` (padrão `/content/entrada`, `/content/prontos`, `large-v3`);
`caso2 [quadros=48] [amostras=64]`; `caso1 [modelo=qwen2.5:14b]`.

### Passo 6 — Guardar e desligar
🧠 você
```python
from google.colab import files; files.download('/content/render/cafe.mp4')
```
Depois: **Ambiente de execução → Desconectar e excluir ambiente de execução**.
Conferência: o canto superior direito mostra **Reconectar**, e o painel de Recursos para de descontar.

## 5. Agendamento e monitoramento

Não há agendamento: o Colab empresta a máquina enquanto a aba está aberta, e a sessão parada desliga.
Para acompanhar: o painel **Recursos** (ícone de RAM/Disco no canto) mostra as unidades disponíveis e a taxa por hora.
Logs: cada caso imprime na célula; o Ollama grava em `/content/ollama.log`; o colab-mcp grava em `/tmp/colab-mcp-logs/`
no seu computador (ou na pasta de `--log`).

## 6. Quando der errado (erros reais de 07/12/2026)

| Erro | Causa | Correção (já no kit) |
|---|---|---|
| `open() got an unexpected keyword argument 'metadata_errors'` | o PyAV do Colab é antigo para o faster-whisper | o caso 3 decodifica o áudio com o ffmpeg |
| `Library libcublas.so.12 is not found` | o Colab traz outro CUDA; o CTranslate2 pede o 12 | o caso 3 instala `nvidia-cublas-cu12` e `nvidia-cudnn-cu12` e reinicia com o `LD_LIBRARY_PATH` |
| "Nenhum back-end com GPU disponível" / fica em "Alocando" | a placa escolhida esgotou | troque o tipo (T4 ↔ L4) ou recarregue a página |
| o vídeo sumiu | a sessão desligou por ociosidade | baixe logo depois do render (passo 6) |
| a página travou ao colar código grande | texto longo digitado no editor | rode os programas pela linha `wget` do repositório |

## 7. Próximos passos

- Trocar a cena do Blender pelo seu `.blend` (mande o arquivo para o Drive e aponte o caminho).
- Trocar o modelo do caso 1: `python caso.py llama3.1:8b` (modelos menores cabem na T4 com folga).
- Transcrever uma pasta do Drive (monte antes: `from google.colab import drive; drive.mount('/content/drive')`): `python caso.py /content/drive/MyDrive/entrada /content/drive/MyDrive/prontos`.
