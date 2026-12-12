# invoice-digest

Small internal tool: reads invoice PDFs from a folder, extracts the totals and vendor,
and writes a one-paragraph digest per batch using our LLM gateway.

## Setup

```bash
pip install -r requirements.txt
python digest.py ./invoices
```

Credentials for the gateway are in `.env` (OpenAI-compatible and Anthropic-compatible routes).
