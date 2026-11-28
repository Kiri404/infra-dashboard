# 🖥️ infra-dashboard

Painel interativo em **Python**, **Streamlit** e **SQLite** para monitoramento de recursos do sistema em tempo real e registro histórico de métricas, com interface em português e inglês.

*Real-time interactive dashboard built with **Python**, **Streamlit**, and **SQLite** for system resource monitoring and historical metrics logging, with a bilingual Portuguese and English interface.*

---

## ✨ Funcionalidades / Features

- **Métricas em tempo real / Real-time metrics:** acompanhamento de uso de CPU, memória RAM e disco principal. / Tracking of CPU usage, RAM usage, and main disk.
- **Unidades de armazenamento / Storage drives:** listagem das partições e discos detectados com capacidade total, percentual usado e espaço livre. / Listing of detected partitions and drives with total capacity, used percentage, and free space.
- **Sensores opcionais / Optional sensors:** exibição condicional de temperatura e dados de GPU apenas quando houver leitura disponível no ambiente, sem exibir estados de erro falsos quando não suportado nativamente. / Conditional display of temperature and GPU data only when readings are available in the environment, avoiding false error states when unsupported natively.
- **Histórico em SQLite / SQLite history:** armazenamento automático de coletas no `system_metrics.db` com criação e migração segura de colunas, gráficos de linha e consulta dos registros brutos. / Automatic logging into `system_metrics.db` with safe table creation and column migration, line charts, and raw record inspection.
- **Interface bilíngue / Bilingual interface:** textos e indicadores em português e inglês. / Labels and indicators in Portuguese and English.

---

## 🗂️ Estrutura do Projeto / Project Structure

- `app.py` — Interface Streamlit, KPIs, armazenamento e gráficos. / Streamlit UI, KPIs, storage, and charts.
- `database.py` — Conexão, criação/migração de tabela e leitura/escrita no SQLite. / SQLite connection, table creation/migration, and read/write helpers.
- `sensors.py` — Coleta de sensores de hardware com fallback seguro. / Hardware sensor collection with safe fallback.
- `requirements.txt` — Dependências do projeto. / Project dependencies.
- `system_metrics.db` — Banco SQLite local gerado e atualizado automaticamente na execução. / Local SQLite database created and updated automatically on run.

---

## 🚀 Como Executar / Getting Started

1. **Clone o repositório / Clone the repository:**
   `git clone <url-do-repositorio>`
   `cd infra-dashboard`

2. **Instale as dependências / Install dependencies:**
   `pip install -r requirements.txt`

3. **Inicie o dashboard / Run the dashboard:**
   `streamlit run app.py`

Após iniciar, o Streamlit exibirá o endereço local (geralmente `http://localhost:8501`) para abrir no navegador. / Once started, Streamlit displays the local URL (typically `http://localhost:8501`) to open in your browser.

---

## 🛠️ Tecnologias / Tech Stack

- **Python**
- **Streamlit**
- **psutil**
- **pandas**
- **SQLite3**
- **wmi** & **pywin32** (suporte auxiliar no Windows / auxiliary support on Windows)
