# Goal — colab-kit-videos

- **Início:** 2026-12-06 21:59 · **Agente:** Claude (sessão interativa com o Nei)
- **Tetos:** compute units do Colab: poucas por caso (só os 3 testes); nenhuma API sem OK; HeyGen só pelo estúdio.

## Resultado
Kit `inematds/google-free` (guia PT/EN/ES + PLAYBOOK + scripts dos 3 casos testados no Colab) publicado e no portal; explicativo 16:9 no lives1 e 2 shorts ~30 s (lives7, lives1) publicados; tópicos no INEMA.GOOGLE e INEMA.AGENTES. Pedido: ~/projetos/output/explica-nOk4XbwZvwE/PEDIDO.md.

## Critérios de pronto (verificáveis)
**Função**
- [ ] `git -C ~/projetos/google-free ls-remote origin main` → hash igual ao `git rev-parse HEAD` local
- [ ] `curl -s -o /dev/null -w '%{http_code}' https://inematds.github.io/google-free/guia/` → 200 (idem `/guia/en/` e `/guia/es/`)
- [ ] `ls ~/projetos/google-free/{PLAYBOOK.md,README.md,casos/}` → existem; README tem "O processo, do início ao fim"
- [ ] `ls ~/projetos/output/explica-nOk4XbwZvwE/provas/` → ≥ 3 prints reais (um por caso) rodados no Colab da conta do plano
- [ ] `grep -c google-free ~/projetos/portal/src/data/*.ts` → ≥ 1, e os 3 vídeos no quadro de vídeos
- [ ] link do YouTube do 16:9 (lives1) e dos 2 shorts gravados em ~/projetos/output/explica-nOk4XbwZvwE*/PUBLICADO.md
**Regressão**
- [ ] `python3 checar_chamada.py` e `critico_chamada.py` (refazvideo) → aprovados nos 3 roteiros; `qa_viral.py` aprovado nos shorts
**Limite**
- [ ] nenhum MP4/PNG de produção commitado no refazvideo; nenhuma senha/chave digitada; frases sobre custo seguem fatos/FATOS.md (grátis = "sem custo extra no plano" ou "Colab grátis com limites")
- [ ] ≥ 1 h entre o 16:9 e o short no lives1
