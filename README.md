# Financial AI Agent

A multi-agent financial assistant built with Python, Groq, Phidata, DuckDuckGo search, and Yahoo Finance tools. It combines web-based financial news with stock and company information to produce a structured summary.

## Features

- **Web Search Agent:** searches the web for recent financial news and information.
- **Finance AI Agent:** retrieves stock prices, analyst recommendations, company information, and company news through Yahoo Finance tools.
- **Financial Assistant:** coordinates both agents and combines their information into one response.
- Displays tool activity and formats responses in Markdown.

## Project files

```text
financial-ai-agent/
├── financial_agent.py   # Main executable agent code
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment variables (no real keys)
├── .gitignore           # Excludes secrets and generated files
└── README.md            # Project documentation
```

## Requirements

- Python 3.9 or newer
- A Groq API key
- A Phidata API key

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/financial-ai-agent.git
cd financial-ai-agent
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure API keys

Make a copy of `.env.example` and name it `.env`.

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**macOS/Linux:**

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder values with your own API keys:

```env
GROQ_API_KEY=your_actual_groq_key
PHI_API_KEY=your_actual_phi_key
```

Keep `.env` private. It is excluded by `.gitignore`; only `.env.example` should be uploaded.

### 5. Run the agent

```bash
python financial_agent.py
```

The default example asks the assistant to summarize analyst recommendations and recent news for Infosys. You can edit the prompt in the `if __name__ == "__main__":` block to research another company.

## Important notes

- Market data and analyst information can be delayed, incomplete, or changed by providers.
- This project is for educational and informational purposes only. It does not guarantee accuracy and is not a substitute for independent research or advice from a qualified financial professional.
- API access and package compatibility may change. If installation or execution fails, check the current Phidata and Groq documentation for updated package requirements.

## Tech stack

Python · Phidata · Groq · DuckDuckGo · Yahoo Finance · python-dotenv
