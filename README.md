# n8n AI Workflow System

> 🤖 AI-powered workflow automation system built on [n8n](https://n8n.io), specializing in content creation, intelligent research coordination, and multi-agent task orchestration.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/zenggaofeng001/n8n-ai-workflow-system)](https://github.com/zenggaofeng001/n8n-ai-workflow-system/stargazers/)

## What This Does

This system extends n8n with AI capabilities:

- **Auto Node Knowledge Graph** — Scans and maps all available n8n nodes automatically
- **AI Workflow Generator** — Creates n8n workflows from natural language prompts using LangChain + Gemini
- **Intelligent Research Coordinator** — Multi-agent pipeline for content research, analysis, and synthesis
- **Auto Backend Health Check** — Monitors AI backend services (Gemini, DeepSeek) with automatic failover
- **Knowledge Base Sync** — Keeps n8n workflow knowledge updated from official docs
- **Content Creation Pipeline** — Automated pipeline for generating, optimizing, and publishing content

## Architecture

\\\
User Request
    ↓
n8n Workflow Engine
    ↓
AI Backend (Gemini / DeepSeek via LangChain)
    ↓
Auto Node Selector (knowledge graph)
    ↓
Workflow Execution / Output
\\\

## Prerequisites

- Python 3.8+
- Docker & Docker Compose
- n8n instance (self-hosted recommended)
- API keys: Google Gemini / DeepSeek (optional)

## Quick Start

\\\ash
# Clone the repo
git clone https://github.com/zenggaofeng001/n8n-ai-workflow-system.git
cd n8n-ai-workflow-system

# Install Python dependencies
pip install -r requirements-sync.txt
pip install -r requirements-ai-backend.txt

# Start n8n with AI backend
docker-compose -f docker-compose-n8n-ai.yml up -d

# Run health check
python system_health_check.py

# Run the AI workflow test
python test_n8n_ai_e2e.py
\\\

## Core Scripts

| Script | Purpose |
|--------|---------|
| \system_health_check.py\ | Check all AI backend services health |
| \	est_n8n_ai_e2e.py\ | End-to-end test of AI workflow pipeline |
| \workflow_analyzer.py\ | Analyze and optimize n8n workflows |
| \uto_knowledge_updater.py\ | Auto-sync n8n node documentation |
| \gemini_workflow_generator.py\ | Generate workflows from prompts |
| \uto_node_health_check.py\ | Monitor LangChain nodes availability |

## Project Structure

\\\
n8n-ai-workflow-system/
├── ai-backend-service.py      # Core AI backend service
├── auto_start_ai_backend.py   # Auto-restart wrapper
├── workflow_analyzer.py        # Workflow analysis tool
├── system_health_check.py      # System health monitor
├── auto_knowledge_updater.py   # Knowledge sync
├── langchain-installation-guide.md
├── 安装说明.md                  # Chinese setup guide
├── docker-compose-n8n-ai.yml   # Docker stack
└── README.md
\\\

## Configuration

Copy \.env.example\ to \.env\ and fill in:

\\\env
GEMINI_API_KEY=your_gemini_key_here
DEEPSEEK_API_KEY=your_deepseek_key_here
N8N_URL=http://localhost:5678
N8N_API_KEY=your_n8n_api_key
\\\

## Features in Detail

### AI Workflow Generator

Generate n8n workflows from natural language:

\\\ash
python gemini_workflow_generator.py
\\\

### Auto Node Health Check

Automatically test and report on all LangChain nodes:

\\\ash
python auto_node_health_check.py
\\\

### Knowledge Base Sync

Keep your workflow knowledge current:

\\\ash
python auto_knowledge_updater.py
\\\

## Chinese Documentation

中文说明请查看 [安装说明.md](安装说明.md)

## Contributing

Contributions welcome! Please read the issues and submit PRs.

## License

MIT License — see [LICENSE](LICENSE) file.

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=zenggaofeng001/n8n-ai-workflow-system&type=Date)](https://star-history.com/#zenggaofeng001/n8n-ai-workflow-system&type=Date)