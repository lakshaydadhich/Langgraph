# LangGraph Playground

Personal learning repo for **LangGraph** workflows (mostly Jupyter notebooks) + a couple of **Streamlit** chatbot demos (Gemini via `langchain-google-genai`) and a small **Postgres** `docker-compose.yml` for persistence experiments.

## Contents (expand)

<details>
  <summary><b>Click to expand</b></summary>

- [Quickstart](#quickstart)
- [Projects](#projects)
- [Notebooks](#notebooks)
- [Postgres (Docker)](#postgres-docker)
- [Secrets](#secrets)
- [Pushing to GitHub](#pushing-to-github-quick-checklist)

</details>

## Quickstart

### 1) Create a virtualenv + install deps

```bash
python -m venv .venv
```

```bash
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
```

```bash
pip install -r requirements.txt
```

### 2) Configure environment variables

Copy `.env.example` to `.env` and set your key:

```bash
# macOS/Linux
cp .env.example .env
```

```powershell
# Windows (PowerShell)
Copy-Item .env.example .env
```

## Projects

<details>
  <summary><b>chatbot_using_langgraph_streamlit</b> - Streamlit chat UI (single response)</summary>

- Backend: `chatbot_using_langgraph_streamlit/langgraph_backend.py`
- Frontend: `chatbot_using_langgraph_streamlit/streamlit_frontend.py`
- Run:
  ```bash
  cd chatbot_using_langgraph_streamlit
  streamlit run streamlit_frontend.py
  ```

</details>

<details>
  <summary><b>chatbot_using_langgraph_streamlit_with_streaming</b> - Streamlit chat UI (token/message streaming)</summary>

- Backend: `chatbot_using_langgraph_streamlit_with_streaming/langgraph_backend.py`
- Frontend: `chatbot_using_langgraph_streamlit_with_streaming/streamlit_frontend.py`
- Run:
  ```bash
  cd chatbot_using_langgraph_streamlit_with_streaming
  streamlit run streamlit_frontend.py
  ```

</details>

## Notebooks

Most notebooks live at the repo root, plus:

- `Notes/Notes.ipynb`
- `Practise/*.ipynb`
- `memory/*.ipynb`

To run notebooks locally, install Jupyter (not included in `requirements.txt`):

```bash
pip install jupyterlab
jupyter lab
```

## Postgres (Docker)

This repo includes `docker-compose.yml` that starts a local Postgres container:

```bash
docker compose up -d
```

- Host port: `5442`
- Container port: `5432`
- User/Password/DB: `postgres` / `postgres` / `postgres`

Stop:

```bash
docker compose down
```

## Secrets

- Do **not** commit `.env` (API keys). This repo’s `.gitignore` excludes it.
- If you ever committed a key to GitHub, rotate/revoke it immediately.

## Pushing to GitHub (quick checklist)

```bash
git init
git add .
git commit -m "Initial commit"
```

Before pushing, double-check that secrets and local envs are not staged:

```bash
git status
```
