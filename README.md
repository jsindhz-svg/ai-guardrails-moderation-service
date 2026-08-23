# AI Model Guardrails & Real-Time Content Moderation Proxy Service

An enterprise-grade, low-latency AI security proxy gateway designed to intercept user requests and LLM completions in real time. It enforces OWASP LLM Top 10 compliance by sanitizing PII, blocking jailbreak/prompt injections, and preventing sensitive data exfiltration—all while maintaining a strict sub-50ms latency SLA.

## Architecture & Features

- **Phase 1: Input PII Scrubbing:** Integrated Microsoft Presidio and regex heuristics to detect and redact sensitive user information (emails, SSNs, phone numbers, credit cards, and raw API key tokens).
- **Phase 2 & 3: Prompt Injection & Jailbreak Defense:** Fast rule-based heuristic scanning for system prompt overrides, instruction resets, and unrestricted mode toggles before contacting LLM backends.
- **Phase 4: Output Exfiltration Filtering:** Response scanning to catch and redact leaked system secrets, tokens, or private keys before returning payloads to the client.
- **Latency Overhead Guarantee:** Engineered for sub-50ms moderation pipeline latency verified with Pytest integration benchmarks.

## Setup & Running

```bash
# Create virtual environment & install dependencies
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Run the test suite
pytest -v

# Start the proxy gateway
uvicorn app.main:app --reload