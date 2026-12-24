<div align="center">
<a href="https://ashvathram.github.io"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="860" alt="A maze built from the letters of my name, solving itself as walls are drawn and the goal is moved. Below it: Ashvathram B, CSE at SASTRA, class of 2027, ML models and the systems around them. Focus: vision for solar faults, RL for legged robots, RAG on Postgres. Status: open to SWE and ML internships.">
</picture></a>
</div>

I'm a CSE undergrad at **SASTRA Deemed to be University** (class of 2027). I build ML models **and** the production systems around them. My research is computer vision for solar panel faults and reinforcement learning for legged robots: as Core Team Lead at the SASTRA Robotics Club, I lead RL research for our quadruped. When a model works, I ship it with FastAPI, React, PostgreSQL, Docker and AWS.

### `❯ ls ~/selected-work`

<p align="center">
<a href="https://huggingface.co/spaces/Raminnit/FADNet-Thermal-Detection"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/fadnet-dark.svg"><img src="assets/cards/fadnet-light.svg" width="49%" alt="FADNet: YOLOv11m-based solar thermal defect detector, 91.51% mAP@0.5. Opens the live demo."></picture></a>
<a href="https://ashvathram.github.io/PathFinder/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/pathfinder-dark.svg"><img src="assets/cards/pathfinder-light.svg" width="49%" alt="PathFinder: draw a map and watch 18 pathfinding algorithms explore it. Opens the live demo."></picture></a>
<a href="https://github.com/Ashvathram/WinterHacks"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/warmroute-dark.svg"><img src="assets/cards/warmroute-light.svg" width="49%" alt="WarmRoute: warming-center space map on AWS with an Amazon Bedrock assistant. Opens the repository."></picture></a>
<a href="https://github.com/Ashvathram/grantha-pg-ocr"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/grantha-pg-ocr-dark.svg"><img src="assets/cards/grantha-pg-ocr-light.svg" width="49%" alt="Grantha PG-OCR: palm-leaf manuscript OCR, translation and search running entirely inside PostgreSQL. 5th nationally at GDG Stack Unknown. Opens the repository."></picture></a>
<a href="https://github.com/Ashvathram/rag_project"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/hybrid-rag-dark.svg"><img src="assets/cards/hybrid-rag-light.svg" width="49%" alt="Hybrid-Search RAG: document Q&A with cited answers; hybrid search lifts recall@1 from 0.66 to 0.76 on large chunks. Opens the repository."></picture></a>
<a href="https://ashvathram.github.io"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/portfolio-dark.svg"><img src="assets/cards/portfolio-light.svg" width="49%" alt="My portfolio: solve a maze made of my name, train an agent and tune a search engine in the browser. Opens the site."></picture></a>
</p>

<p align="center"><sub>
try them live → <a href="https://huggingface.co/spaces/Raminnit/FADNet-Thermal-Detection">FADNet demo</a> · <a href="https://ashvathram.github.io/PathFinder/">PathFinder</a> · <a href="https://spotify-taste-alxpezrachcakrprmwwyq5.streamlit.app/">Spotify Taste</a> · <a href="https://ashvathram.github.io">interactive portfolio</a>
</sub></p>

### `❯ ls ~/more`

| Project | What it is | Note |
|---|---|---|
| **TriModal-PVNet** | 21-class solar fault classification from EL, thermal and RGB images, using three modality-isolated ConvNeXt V2 + CBAM branches | Macro-F1 **98.5% EL · 94.1% RGB · 84.5% IR** · paper under submission |
| **[MuJoCo RL](https://github.com/Ashvathram/Reinforcement_Learning)** | PPO agent for MuJoCo's HalfCheetah with Stable-Baselines3, plus a log of every setup problem and its fix | Where my RL work started |
| **[OS Visualizer](https://github.com/Ashvathram/OS-Visualizer)** | Step-through simulations of CPU scheduling, memory allocation and deadlock detection | Streamlit web app + pygame desktop app |
| **[Spotify Taste](https://github.com/Ashvathram/spotify-taste)** | Clusters my listening history into five mood personas and maps my taste in 2D with UMAP | [Live app](https://spotify-taste-alxpezrachcakrprmwwyq5.streamlit.app/) |
| **[Black-Scholes pricer](https://github.com/Ashvathram/Quant)** | European option pricer with all five Greeks; checks its own math on every run | Single file, no setup |
| **[GharCheck](https://github.com/Ashvathram/GharCheck)** | Concept for scanning a rental flat with your phone before signing, and protecting your deposit after | iQOO Builders Cup 2026 · Round 1 |

### `❯ cat stack.yml`

```yaml
ml:        [PyTorch, OpenCV, YOLOv11, ConvNeXt V2, timm, Hugging Face]
rl:        [Stable-Baselines3, MuJoCo, Gymnasium]
backend:   [Python, C++, SQL, FastAPI, PostgreSQL, pgvector, Docker, Linux]
cloud:     [AWS Lambda, DynamoDB, Bedrock, SAM, Amplify]
frontend:  [React, TypeScript, Vite, vanilla JS]
llm:       [Ollama, Claude API, Gemini]
```

### `❯ git log`

<!--LOG:START-->
```console
$ git log --oneline   # my latest public commits, refreshed daily
3b1e7f5  2026-12-24  Ashvathram.github.io    Make the portfolio interactive with a maz…
3e563c7  2026-12-24  Ashvathram.github.io    Correct the HalfCheetah RL project card t…
fe3704d  2026-12-23  PathFinder              Publish the web app to GitHub Pages witho…
1d6c7e3  2026-12-23  pathfinder-api          Keep the local server off the live databa…
e664fe4  2026-12-23  pathfinder-api          Run the API next to its database
f9d980a  2026-12-23  PathFinder              Use a free address for the hosted site
a5520d1  2026-12-21  Reinforcement_Learning  Fix clone instructions in README
531a9ae  2026-12-19  WinterHacks             Add who-can-stay filters and stale-count…
```
<!--LOG:END-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/profile-night-green.svg">
  <img src="profile-3d-contrib/profile-green.svg" width="100%" alt="3D bar chart of my GitHub contributions over the last year, with totals by language.">
</picture>

### `❯ ./contact.sh`

<p>
<a href="https://ashvathram.github.io"><img src="https://img.shields.io/badge/portfolio-ashvathram.github.io-38e8a0?style=flat-square&logo=githubpages&logoColor=white&labelColor=0b0f14" alt="Portfolio: ashvathram.github.io"></a>
<a href="https://www.linkedin.com/in/ashvathram-b"><img src="https://img.shields.io/badge/linkedin-ashvathram--b-38e8a0?style=flat-square&labelColor=0b0f14" alt="LinkedIn: ashvathram-b"></a>
<a href="mailto:ashvath004@gmail.com"><img src="https://img.shields.io/badge/email-ashvath004@gmail.com-38e8a0?style=flat-square&logo=gmail&logoColor=white&labelColor=0b0f14" alt="Email: ashvath004@gmail.com"></a>
</p>

<sub>Everything above is generated in this repo: <a href="scripts/build_assets.py">the SVGs</a> by a script, and <a href="scripts/update_log.py">the git log</a> and 3D graph by a daily <a href=".github/workflows/refresh.yml">workflow</a>. The only outside images are the shields.io badges above.</sub>
