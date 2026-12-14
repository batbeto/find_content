# find_content — skills do Adalberto para o Claude

Coleção de skills para pesquisar conteúdo e produzir vídeos (documentários realistas, desenho 3D, animação em código), além das skills dos projetos (MyBI, Econcenter, Linen ERP).

## Skills

| Skill | Para que serve |
|---|---|
| `criar-documentario` | Documentários em pt-BR com imagens realistas, clipes de IA e **modo motion** (globo, mapas, carimbos e contadores em código, via HyperFrames). Inclui o método LABS e as regras de abertura impactante. |
| `desenho-animado-viral` | Vídeos em desenho 3D (motor three.js próprio): documentários de banda no YouTube, Reels e edição de vídeo gravado. |
| `pesquisa-multifontes` | Pesquisa em várias fontes, com datas, links e créditos (passo 0 dos vídeos). |
| `youtube` | Estratégia, SEO, roteiro, thumbnails e análise de canal. |
| `video-historia-mybi` | Reels da MyBI no formato história. |
| `biblioteca-central` | Reaproveitar a biblioteca central antes de criar código. |
| `seguro` | Revisão de segurança de apps web (27 pontos). |
| `ponytail` | Modo "mudança mínima" para código. |
| `find-skills` | Descobrir e instalar skills. |
| `econcenter-regras` | Regras do sistema Econcenter. |
| `banco-linen-erp` | Banco Firebird do Linen ERP. |

## Como instalar no Claude
- **claude.ai / app:** Configurações › Capacidades › Skills › Enviar skill. Compacte cada pasta de `skills/` em `.zip` (ou use `instalar.ps1`, que gera os zips em `dist/`) e envie.
- **Claude Code:** copie as pastas para `~/.claude/skills/` (ou `.claude/skills/` do projeto).

## Pré-requisitos (para os vídeos)

As skills de vídeo rodam no ambiente do Claude (Linux na nuvem) ou no seu PC. O que precisam:

| Item | Versão | Usado por |
|---|---|---|
| Python | 3.10+ | todas as ferramentas `kit/tools/*.py` |
| Pacotes Python | `numpy opencv-python-headless pillow scipy` | renderização, overlays, mixagem |
| `kokoro-onnx` (opcional) | via pip | voz grátis offline (`voz.py`, vozes pm_alex, pm_santa e pf_dora) |
| `edge-tts` | via pip, **no PC** | vozes Thalita e Antonio (a nuvem não alcança o serviço da Microsoft) |
| FFmpeg | 6+ | encode, loudness −14 LUFS, QA |
| Node.js | 22.19+ | HyperFrames (modo motion) e o motor 3D |
| Google Chrome / Chromium | recente | render do HyperFrames e do motor 3D (Playwright) |
| npm (modo motion) | `hyperframes gsap d3-geo d3-array topojson-client world-atlas` | globo, mapas e animações em código |
| npm/pip (desenho 3D) | `playwright` (instalado pelo `kit/tools/setup.sh`) | render dos quadros |
| Fontes | Crimson Text (OFL, já em `kit/motion/fonts`) | tipografia do modo motion |

Instalação rápida (Linux/macOS):
```bash
pip install numpy opencv-python-headless pillow scipy kokoro-onnx edge-tts
npm i -g hyperframes
# ffmpeg e Chrome pelo gerenciador de pacotes do sistema
```
No Windows (PowerShell):
```powershell
py -m pip install numpy opencv-python-headless pillow scipy edge-tts
winget install Gyan.FFmpeg OpenJS.NodeJS.LTS Google.Chrome
npm i -g hyperframes
```

## Conectores e serviços opcionais
- **Canva** (conector do claude.ai): gera imagens 9:16/16:9 e vídeo por IA (sujeito à cota do plano).
- **Higgsfield** (conector MCP): imagens, cenas e voz para os vídeos.
- **Blender MCP** (github.com/ahujasid/blender-mcp): cenas 3D; roda no PC com Blender e o add-on.
- **Windsor.ai**: publicar Reels (precisa de URL pública do MP4).

## Licenças
Cada skill traz seu `LICENCAS.md` quando inclui código de terceiros (three.js e toon library MIT, GSAP Standard License, d3 ISC, Natural Earth domínio público, Crimson Text OFL, vozes Kokoro Apache-2.0).

## Git: publicar e atualizar este repositório

Primeira vez (pasta já com o commit, repositório no GitHub já existente):
```powershell
cd "<pasta>\find_content"
git remote add origin https://github.com/batbeto/find_content.git   # se já existir: git remote set-url origin https://github.com/batbeto/find_content.git
git fetch origin
git merge origin/main --allow-unrelated-histories -m "Junta com o repositorio existente"
# se der conflito no README.md, fique com esta versão:
git checkout --ours README.md
git add README.md
git commit -m "Junta com o repositorio existente"
git push -u origin main
```

Depois de mudar alguma skill:
```powershell
git add -A
git commit -m "Atualiza skills"
git push
```

Baixar as mudanças feitas em outro computador:
```powershell
git pull
```

Clonar em outro PC ou outra conta:
```powershell
git clone https://github.com/batbeto/find_content.git
cd find_content
powershell -ExecutionPolicy Bypass -File instalar.ps1   # gera dist\<skill>.zip para enviar ao claude.ai
```

Os avisos "LF will be replaced by CRLF" no Windows não são erro. O arquivo `.gitattributes` mantém os scripts `.sh` no formato Linux.
