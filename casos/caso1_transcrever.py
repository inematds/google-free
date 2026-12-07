#!/usr/bin/env python3
"""Caso 1 — transcrição em lote na GPU do Colab.

Coloque áudios/vídeos em ENTRADA (padrão /content/entrada; no Drive: /content/drive/MyDrive/entrada)
e as legendas .srt saem em SAIDA. Sem arquivos, gera 3 falas de teste com espeak-ng.
Uso no Colab:  !python caso1_transcrever.py [entrada] [saida] [modelo]
"""
import json, pathlib, subprocess, sys, time

ENTRADA = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/content/entrada")
SAIDA = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "/content/prontos")
MODELO = sys.argv[3] if len(sys.argv) > 3 else "large-v3"
EXT = {".mp3", ".wav", ".m4a", ".mp4", ".mov", ".mkv", ".webm", ".ogg", ".flac"}

if not __import__("os").environ.get("CASO1_LIBS"):
    # O faster-whisper (CTranslate2) pede o cuBLAS/cuDNN do CUDA 12; o Colab (dez/2026) traz outra versão.
    # Instala as bibliotecas cu12 pelo pip e reinicia o script com elas no LD_LIBRARY_PATH.
    import os
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "faster-whisper",
                    "nvidia-cublas-cu12", "nvidia-cudnn-cu12==9.*"], check=True)
    import nvidia.cublas.lib, nvidia.cudnn.lib
    libs = [os.path.dirname(nvidia.cublas.lib.__file__), os.path.dirname(nvidia.cudnn.lib.__file__)]
    env = dict(os.environ, CASO1_LIBS="1",
               LD_LIBRARY_PATH=":".join(libs + [os.environ.get("LD_LIBRARY_PATH", "")]))
    os.execve(sys.executable, [sys.executable] + sys.argv, env)
ENTRADA.mkdir(parents=True, exist_ok=True)
SAIDA.mkdir(parents=True, exist_ok=True)
if not any(p.suffix.lower() in EXT for p in ENTRADA.iterdir()):
    subprocess.run("apt-get -qq install -y espeak-ng > /dev/null", shell=True, check=True)
    falas = ["Hoje eu vou mostrar como usar a placa de vídeo do Colab a partir do seu agente.",
             "As unidades de computação já vêm no plano que você paga, sem custo extra.",
             "Coloque as gravações numa pasta e as legendas saem prontas em outra pasta."]
    for i, f in enumerate(falas, 1):
        subprocess.run(["espeak-ng", "-v", "pt-br", "-s", "150", "-w", str(ENTRADA / f"teste{i}.wav"), f], check=True)

import numpy as np  # noqa: E402
from faster_whisper import WhisperModel  # noqa: E402


def audio_16k(arq):
    """Decodifica com o ffmpeg (16 kHz, mono). O decodificador interno usa o PyAV, e a versão do PyAV
    que vem no Colab (dez/2026) recusa o parâmetro metadata_errors do faster-whisper."""
    bruto = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(arq), "-f", "s16le",
                            "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(bruto, np.int16).astype(np.float32) / 32768.0

t0 = time.time()
modelo = WhisperModel(MODELO, device="cuda", compute_type="float16")
carga = time.time() - t0


def ts(s):
    h, r = divmod(s, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


feitos, audio_total = [], 0.0
t1 = time.time()
for arq in sorted(p for p in ENTRADA.iterdir() if p.suffix.lower() in EXT):
    segs, info = modelo.transcribe(audio_16k(arq), language="pt", vad_filter=True)
    linhas = []
    for i, s in enumerate(segs, 1):
        linhas += [str(i), f"{ts(s.start)} --> {ts(s.end)}", s.text.strip(), ""]
    (SAIDA / (arq.stem + ".srt")).write_text("\n".join(linhas), encoding="utf-8")
    audio_total += info.duration
    feitos.append(arq.name)
    print(f"ok {arq.name} ({info.duration:.1f} s de áudio)")
    print("   ", " ".join(l for l in linhas[2::4]))
gpu = subprocess.run(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip()
print(json.dumps({"caso": "transcricao", "gpu": gpu, "modelo": MODELO, "arquivos": len(feitos),
                  "audio_s": round(audio_total, 1), "carga_modelo_s": round(carga, 1),
                  "transcricao_s": round(time.time() - t1, 1), "saida": str(SAIDA)}, ensure_ascii=False))
