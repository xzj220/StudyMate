<div align="center">

<p align="center"><img src="assets/figs/logo/logo.png" alt="StudyMate logo" height="56" style="vertical-align: middle;">&nbsp;<img src="assets/figs/logo/banner.png" alt="StudyMate" height="48" style="vertical-align: middle;"></p>

# StudyMate: AI-Powered Personalized Learning Assistant

<p align="center">
  <a href="https://studymate.ai" target="_blank"><img alt="Docs — studymate.ai" src="https://img.shields.io/badge/Docs-studymate.ai%20%E2%86%97-0A0A0A?style=for-the-badge&labelColor=F5F5F4" height="36"></a>
</p>

<p align="center">
  <a href="README.md"><img alt="English" height="40" src="https://img.shields.io/badge/English-BCDCF7"></a>&nbsp;
  <a href="assets/README/README_CN.md"><img alt="简体中文" height="40" src="https://img.shields.io/badge/简体中文-CDCFD4"></a>
</p>

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Next.js 16](https://img.shields.io/badge/Next.js-16-000000?style=flat-square&logo=next.js&logoColor=white)](https://nextjs.org/)
[![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)

[Features](#-key-features) · [Get Started](#-get-started) · [Architecture](#-architecture) · [Demo](#demo) · [Contributing](#contributing)

</div>

---

## Overview

StudyMate is an intelligent learning assistant platform that combines AI-powered tutoring, knowledge management, and personalized learning paths. Built with modern web technologies and multi-agent architecture, it provides a comprehensive learning experience for students of all levels.

### Key Innovations

1. **Adaptive Learning Engine**: Automatically adjusts difficulty and content based on learner performance
2. **Multi-Modal Knowledge Base**: Supports text, images, videos, and interactive content
3. **Collaborative Learning**: Real-time study groups and peer-to-peer learning features
4. **Progress Analytics**: Detailed insights into learning patterns and knowledge gaps

## Features

### Core Capabilities

- **AI Tutoring**: 24/7 personalized tutoring with adaptive explanations
- **Knowledge Management**: Organize and retrieve learning materials efficiently
- **Study Planning**: AI-generated study schedules based on goals and deadlines
- **Performance Tracking**: Visual dashboards showing learning progress
- **Collaborative Tools**: Group study sessions and shared notes

### Technical Highlights

- **Multi-Agent Architecture**: Specialized agents for different learning tasks
- **RAG-Enhanced Retrieval**: Accurate information retrieval from large knowledge bases
- **Real-time Collaboration**: WebSocket-based live updates and notifications
- **Responsive Design**: Works seamlessly on desktop and mobile devices

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    StudyMate Platform                   │
├─────────────────────────────────────────────────────────┤
│  Frontend (Next.js 16 + React 19)                       │
│  ├── Dashboard & Analytics                              │
│  ├── Knowledge Base Interface                           │
│  ├── AI Chat & Tutoring                                 │
│  └── Collaborative Workspace                            │
├─────────────────────────────────────────────────────────┤
│  Backend (FastAPI + Python 3.11+)                       │
│  ├── API Layer & Authentication                         │
│  ├── Multi-Agent Orchestrator                           │
│  ├── RAG Pipeline (LlamaIndex)                          │
│  └── Real-time WebSocket Server                         │
├─────────────────────────────────────────────────────────┤
│  Data Layer                                             │
│  ├── Vector Database (FAISS/Pinecone)                   │
│  ├── Document Store (PostgreSQL)                        │
│  └── Cache Layer (Redis)                                │
└─────────────────────────────────────────────────────────┘
```

## Getting Started

### Prerequisites

- Python 3.11 or higher
- Node.js 18+ (for frontend development)
- PostgreSQL (for data storage)
- Redis (for caching)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/studymate.git
   cd studymate
   ```

2. **Set up Python environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -e ".[dev]"
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and database settings
   ```

4. **Initialize the application**
   ```bash
   studymate init
   ```

5. **Start the server**
   ```bash
   studymate start
   ```

6. **Access the application**
   Open http://localhost:3782 in your browser

## Usage Examples

### Basic Learning Session

```python
from studymate import StudyMate

# Initialize the assistant
assistant = StudyMate()

# Ask a question
response = assistant.ask("Explain quantum computing in simple terms")
print(response)

# Create a study plan
plan = assistant.create_study_plan(
    subject="Machine Learning",
    duration="2 weeks",
    daily_hours=2
)
```

### Advanced Features

```python
# Generate practice questions
questions = assistant.generate_questions(
    topic="Data Structures",
    difficulty="intermediate",
    count=10
)

# Analyze learning progress
analytics = assistant.get_analytics()
print(f"Knowledge retention rate: {analytics.retention_rate}%")
```

## Contributing

We welcome contributions! Please read our [Contributing Guidelines](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

### Development Setup

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/

# Run linting
ruff check .
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built upon the foundation of modern AI research
- Inspired by adaptive learning systems
-感谢所有贡献者和开源社区的支持

---

<div align="center">
  <p>Made with ❤️ by StudyMate Team</p>
  <p>© 2026 StudyMate. All rights reserved.</p>
</div>
