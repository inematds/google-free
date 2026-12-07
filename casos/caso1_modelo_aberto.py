#!/usr/bin/env python3
"""Caso 1 — modelo aberto privado na GPU do Colab (Ollama).

Instala o Ollama na máquina do Colab, baixa MODELO e conversa com ele pela API local
(a conversa não vai para a API de nenhuma empresa de IA). Mede tokens por segundo.
Uso no Colab:  !python caso1_modelo_aberto.py [modelo]
"""
import json, subprocess, sys, time, urllib.request

MODELO = sys.argv[1] if len(sys.argv) > 1 else "qwen2.5:14b"
subprocess.run("command -v ollama || (apt-get -qq install -y zstd > /dev/null; curl -fsSL https://ollama.com/install.sh | sh > /dev/null)",
               shell=True, check=True)
subprocess.Popen("nohup ollama serve > /content/ollama.log 2>&1 &", shell=True)
time.sleep(5)
t0 = time.time()
subprocess.run(["ollama", "pull", MODELO], check=True, stdout=subprocess.DEVNULL)
baixar = time.time() - t0


def pergunta(texto):
    corpo = json.dumps({"model": MODELO, "prompt": texto, "stream": False}).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/generate", corpo, {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=600))


pergunta("oi")  # aquece: carrega o modelo na GPU
r = pergunta("Em português, explique em 5 frases curtas o que é uma unidade de computação do Google Colab "
             "e por que rodar um modelo aberto nela deixa a conversa privada.")
print(r["response"].strip())
gpu = subprocess.run(["nvidia-smi", "--query-gpu=name,memory.used,memory.total", "--format=csv,noheader"],
                     capture_output=True, text=True).stdout.strip()
print(json.dumps({"caso": "modelo_aberto", "modelo": MODELO, "gpu": gpu, "download_s": round(baixar, 1),
                  "tokens": r["eval_count"], "tokens_por_s": round(r["eval_count"] / (r["eval_duration"] / 1e9), 1)},
                 ensure_ascii=False))
