# google-free — a GPU do Colab que já vem no seu plano, usada pelo seu agente

Quem assina um plano Google AI (AI Pro, AI Ultra) recebe unidades de computação do Google Colab todo mês, sem pagar nada a mais. O Colab também tem um nível grátis, com limites. Este kit mostra três usos práticos dessa GPU na nuvem, com scripts testados:

| Caso | Script | Medido no Colab Pro (07/12/2026) |
|---|---|---|
| Modelo aberto privado (Ollama) | `casos/caso3_modelo_aberto.py` | T4: qwen2.5:14b a 17,7 tokens/s, 9,2 GB de VRAM |
| Render do Blender na GPU | `casos/caso2_blender.py` | T4: 48 quadros 1280x720, 64 amostras, 21,3 s/quadro · L4: 24 quadros, 32 amostras, 3,9 s/quadro |
| Transcrição em lote (Whisper) | `casos/caso1_transcrever.py` | L4: 16,8 s de áudio em 2,7 s (large-v3) |

## Rodar no Colab (uma célula por caso)

Ambiente de execução → Alterar o tipo → uma GPU (T4 serve). Depois:

```
!wget -q https://raw.githubusercontent.com/inematds/google-free/main/casos/caso3_modelo_aberto.py && python caso3_modelo_aberto.py
```

Troque o nome do arquivo para os outros casos. O disco do Colab é temporário: baixe o que quiser guardar antes de desligar.

Custo medido: os três casos, com erros e repetições, gastaram 1,25 das 600 unidades da conta (T4 ~1,32 unidade/h, L4 ~2,73/h no painel; a taxa muda com a procura). Se a GPU escolhida estiver esgotada, troque o tipo (T4 ↔ L4).

Guia completo, PLAYBOOK e o uso pelo Colab MCP (Claude Code, Gemini CLI): em construção.
