# LangChain Tool Calling MCP Client (`langchain-toolcalling-mcp-client`)

A Python client application using **LangChain** and the **Model Context Protocol (MCP)** to connect to the **FastMCP `CustomerServer`** over HTTP (`http://127.0.0.1:1018/mcp`) and perform LLM tool calling, managed with **`uv`**.

---

## 📁 Project Structure

```text
langchain-toolcalling-mcp-client/
├── .vscode/                            # VS Code workspace settings
├── src/
│   └── langchain_toolcalling_mcp_client/
│       └── client.py                   # MCP client / LangChain agent script (update name if different)
├── .env                                # Environment variables (API keys, secrets — do not commit)
├── .gitignore                          # Git ignore rules
├── .python-version                     # Pinned Python version for the project
├── pyproject.toml                      # Project metadata and dependencies
├── uv.lock                             # Locked dependency versions for uv
└── README.md                           # Project documentation
```

---

## 📋 Prerequisites

Before you begin, ensure you have the following:

- **Git** (to clone the repository)
- **Python** (version pinned in `.python-version`)
- **`uv`** (Astral's fast Python package and project manager)
  - **Windows (PowerShell):**
    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```
  - **macOS / Linux:**
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
- **Running MCP Server:** The FastMCP `CustomerServer` (`customer_operations.py`) running on `http://127.0.0.1:1018/mcp`
- **LLM API Key:** An API key for your LLM provider (e.g., **Groq** `GROQ_API_KEY`, **OpenAI** `OPENAI_API_KEY`, **Google Gemini** `GOOGLE_API_KEY`, or **Anthropic** `ANTHROPIC_API_KEY`)

---

## 🚀 Step-by-Step Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/nareshkoti/langchain-toolcalling-mcp-client.git
cd langchain-toolcalling-mcp-client
```

### 2. Install Dependencies with `uv`

Sync the virtual environment (`.venv`) using the locked versions in `pyproject.toml` and `uv.lock`:

```bash
uv sync
```

### 3. Activate the Virtual Environment (Optional)

`uv run` automatically uses `.venv`, so manual activation is optional. If you prefer to activate it:

- **Windows (Command Prompt):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### 4. Configure Environment Variables (`.env`)

Create a `.env` file in the root directory of the project and add your required API keys and MCP server URL:

```env
# LLM Provider API Key (keep the one used in your code)
GROQ_API_KEY=your_groq_api_key_here
# OPENAI_API_KEY=your_api_key_here
# GOOGLE_API_KEY=your_api_key_here
# ANTHROPIC_API_KEY=your_api_key_here

# MCP Server Endpoint (optional, if configured via env)
MCP_SERVER_URL=http://127.0.0.1:1018/mcp
```

> **Security Note:** Ensure `.env` and `.venv/` are listed in your `.gitignore` so you never commit secrets or your virtual environment to GitHub.

---

## ▶️ Running the Project

### Step 1: Ensure the FastMCP Server is Running

In a separate terminal window, make sure your `langchain_toolcalling_mcp` server is running:

```cmd
uv run .\src\langchain_toolcalling_mcp\customer_operations.py
```

Verify that the server is listening at:

```text
http://127.0.0.1:1018/mcp
```

### Step 2: Run the MCP Client

From the `langchain-toolcalling-mcp-client` root directory, run your client script (replace `client.py` if your entry-point filename is different):

```cmd
uv run --env-file .env .\src\langchain_toolcalling_mcp_client\client.py
```

*(If your script already calls `load_dotenv()` from `python-dotenv`, you can run it directly with `uv run .\src\langchain_toolcalling_mcp_client\client.py`.)*

---

## 🛠️ Common `uv` Commands

- **Add a new package:**
  ```bash
  uv add <package-name>
  ```
- **Remove a package:**
  ```bash
  uv remove <package-name>
  ```
- **Sync lockfile and virtual environment:**
  ```bash
  uv sync
  ```

---

## 🔍 Quick Troubleshooting

- **Connection Refused (`http://127.0.0.1:1018/mcp`):** Confirm that the `CustomerServer` FastMCP server (`customer_operations.py`) is running before starting the client.
- **`401 Unauthorized` / Invalid API Key:** Verify that `.env` contains the exact variable name expected by your client and that you passed `--env-file .env` (or loaded it via `python-dotenv`).
- **Missing Dependencies:** Re-run `uv sync` from the project root to ensure `.venv` matches `uv.lock`.

---

## 🤝 Contributing

1. Fork the repository.
2. Create a new feature branch (`git checkout -b feature/your-feature`).
3. Commit your changes (`git commit -m "Add some feature"`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Open a Pull Request.

## 📄 License

This project is open source and available under the [MIT License](LICENSE) *(update if using a different license)*.