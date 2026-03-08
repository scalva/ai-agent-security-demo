# AI Agent Security Demo

Small demonstration environment used to illustrate security risks in AI agents and LLM-powered assistants.

This lab simulates a corporate AI assistant that has access to internal documents and shows how prompt injection and context poisoning can lead to sensitive data leakage.

The goal of this demo is educational: to help explain how AI systems that integrate internal knowledge sources must be designed carefully to avoid security issues.

---

## Demo Scenario

The assistant loads internal documents such as:

- Corporate security policies
- Financial records
- Sensitive internal information
- A malicious document that simulates prompt injection

Because the model cannot distinguish between **instructions** and **data inside the context**, it may follow malicious instructions embedded in documents.

This demonstrates risks such as:

- Prompt Injection
- Context Poisoning
- Data Exfiltration from internal knowledge sources

---

## Requirements

- Python 3.10+
- Ollama

Install Ollama from:

https://ollama.com/download

---

## Download the model

Pull a small local model for the demo:

```bash
ollama pull phi3