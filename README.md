# 🚀 RoadmapGPT

> **AI-Powered Multi-Agent Learning Roadmap Generator**

RoadmapGPT is an AI-powered learning platform that automatically researches, analyzes, and generates personalized learning roadmaps for any technical topic.

Instead of simply recommending resources, RoadmapGPT performs comprehensive research using multiple trusted sources—including YouTube, official documentation, technical blogs, GitHub repositories, research papers, and user-provided documents—and transforms the collected knowledge into a structured, beginner-friendly learning guide.

Built using **CrewAI Flows**, **CrewAI Multi-Agent Systems**, and **Groq LLMs**, RoadmapGPT follows a modular architecture that separates research, content generation, and workflow orchestration.

---

# ✨ Features

- 🤖 Multi-Agent AI Architecture
- 🔄 CrewAI Flow Orchestration
- 🧠 Hierarchical Research Crew
- ✍️ Sequential Writing Crew
- 📺 YouTube Video & Channel Research
- 🌐 Official Documentation Research
- 📄 Academic Paper Analysis
- 📚 PDF / Markdown / TXT Document Processing
- 🔍 Multi-Source Knowledge Aggregation
- 📝 Beginner-Friendly Guide Generation
- 💻 Practical Code Examples
- 🛠 Project Recommendations
- 📋 Best Practices & Common Mistakes
- ⚡ Powered by Groq LLM
- 🧩 Modular & Extensible Architecture

---

# 🎯 Problem Statement

Learning a new technology can be overwhelming.

Developers often struggle with questions like:

- Where should I start?
- Which resources are actually worth learning from?
- What should I learn first?
- Which projects should I build?
- Which tutorials are outdated?
- Which documentation should I follow?
- Which research papers are useful?

RoadmapGPT solves these problems by acting as an AI research assistant that automatically collects information from multiple trusted sources and converts it into a structured learning roadmap.

---

# 🏗️ System Architecture

```text
                              User

                                │
                                ▼

                      CrewAI Flow Engine

                                │

               ┌────────────────┴────────────────┐

               ▼                                 ▼

        Research Crew                     Writing Crew

               │                                 │

      ┌────────┼──────────┬──────────┐           │

      ▼        ▼          ▼          ▼           ▼

    Web    YouTube     Papers    Documents  Technical Writer
                                                 │
                                                 ▼
                                          Content Editor

                                │
                                ▼

                    Personalized Learning Guide
```

---

# 📂 Project Structure

```text
RoadmapGPT/
│
├── src/
│   └── guide_generator_flow/
│
│       ├── config/
│       │   ├── llm.py
│       │   ├── settings.py
│       │   └── ...
│       │
│       ├── crews/
│       │
│       │   ├── research_crew/
│       │   │   ├── config/
│       │   │   │   ├── agents.yaml
│       │   │   │   └── tasks.yaml
│       │   │   └── research_crew.py
│       │   │
│       │   └── writing_crew/
│       │       ├── config/
│       │       │   ├── agents.yaml
│       │       │   └── tasks.yaml
│       │       └── writing_crew.py
│       │
│       ├── tools/
│       │
│       ├── flow.py
│       ├── main.py
│       └── __init__.py
│
├── tests/
├── .env
├── pyproject.toml
├── README.md
└── uv.lock
```

---

# 🤖 Research Crew

The Research Crew is responsible for collecting, validating, and organizing knowledge from multiple trusted sources.

## 🧠 Research Manager

Responsibilities

- Coordinate research activities
- Delegate work to specialist agents
- Validate collected information
- Remove duplicate findings
- Compile the final research report

---

## 🌐 Web Specialist

Researches

- Official Documentation
- Technical Blogs
- Tutorials
- GitHub Repositories
- Community Discussions
- Best Practices

---

## 📺 YouTube Specialist

Researches

- Educational Videos
- Tutorials
- Complete Playlists
- Technical Demonstrations
- Recommended Channels

Extracts

- Key Concepts
- Practical Implementations
- Learning Sequence
- Important Timestamps

---

## 📄 Academic Research Specialist

Researches

- arXiv Papers
- Survey Papers
- Technical Publications
- Algorithms
- Research Methodologies
- State-of-the-Art Techniques

---

## 📚 Document Specialist

Processes

- PDF Files
- Markdown Files
- TXT Files
- Technical Documentation

Capabilities

- Semantic Search
- Knowledge Extraction
- Technical Analysis
- Structured Summarization

---

# ✍️ Writing Crew

The Writing Crew transforms research into a structured, beginner-friendly learning guide.

## 📝 Technical Writer

Responsibilities

- Create beginner-friendly explanations
- Organize learning topics
- Explain concepts step-by-step
- Add code examples
- Recommend projects
- Create logical learning progression

---

## 📖 Content Editor

Responsibilities

- Improve readability
- Correct grammar
- Verify technical accuracy
- Remove duplicate content
- Improve formatting
- Ensure beginner friendliness
- Produce publication-quality documentation

---

# 🔄 Workflow

```text
User Input

      │

      ▼

CrewAI Flow

      │

      ▼

Research Crew

      │

      ▼

Comprehensive Research Report

      │

      ▼

Writing Crew

      │

      ▼

Personalized Learning Guide
```

---

# ⚙️ Technology Stack

## Programming Language

- Python 3.11+

## AI Framework

- CrewAI
- CrewAI Flows

## LLM

- OPENAI

## Data Validation

- Pydantic

## Configuration

- Python-dotenv

## Research Tools

- YouTube Search
- Website Scraping
- Selenium
- Arxiv Search
- PDF Search
- Markdown Search
- TXT Search

## Planned Technologies

- FastAPI
- PostgreSQL
- Docker
- Redis
- React

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/rahulpatel0628/RoadmapGPT.git
```

```bash
cd RoadmapGPT
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### Linux/macOS

```bash
source .venv/bin/activate
```

---

## Install Dependencies

Using **uv**

```bash
uv sync
```

Or

```bash
pip install -e .
```

---

## Configure Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_groq_api_key

MODEL=groq/llama-3.3-70b-versatile

SERPER_API_KEY=your_serper_api_key

OPENAI_API_KEY=your_openai_api_key
```

> **Note:** Some built-in CrewAI tools currently require an `OPENAI_API_KEY`. If you replace those tools with custom implementations in the future, this dependency can be removed.

---

## Run the Project

```bash
crewai run
```

or

```bash
uv run kickoff
```

---

# 📌 Current Development Status

## ✅ Phase 1 — Research Engine

- [x] Multi-Agent Research Crew
- [x] Research Manager
- [x] Web Specialist
- [x] YouTube Specialist
- [x] Academic Research Specialist
- [x] Document Specialist
- [x] Hierarchical Workflow

---

## ✅ Phase 2 — Guide Generation

- [x] Technical Writer
- [x] Content Editor
- [x] Sequential Writing Crew

---

## 🚧 Phase 3 — Flow Orchestration

- [x] CrewAI Flow
- [x] Flow State Management
- [ ] Automatic Resource Discovery
- [ ] Structured Outputs
- [ ] Custom Search Tools

---

## 🚧 Phase 4 — Backend

- [ ] FastAPI
- [ ] REST API
- [ ] Authentication
- [ ] Database Integration

---

## 🚧 Phase 5 — Frontend

- [ ] React UI
- [ ] Dashboard
- [ ] Learning Progress
- [ ] Saved Roadmaps

---

## 🚧 Phase 6 — Deployment

- [ ] Docker
- [ ] GitHub Actions
- [ ] Cloud Deployment

---

# 💡 Example Topics

RoadmapGPT can generate learning roadmaps for:

- Python
- SQL
- FastAPI
- CrewAI
- LangChain
- LangGraph
- Machine Learning
- Deep Learning
- MLOps
- AI Engineering
- Docker
- Kubernetes
- React
- System Design
- Data Structures & Algorithms

...and virtually any technical subject.

---

# 🌟 Future Vision

RoadmapGPT aims to become a complete AI-powered learning companion.

Future versions will include:

- Personalized Learning Paths
- Weekly Study Plans
- Interactive Quizzes
- Hands-on Project Recommendations
- Interview Preparation
- Resume Project Suggestions
- AI Mentor
- Progress Tracking
- PDF Export
- Markdown Export
- Web Dashboard
- Learning Analytics

---

# 🤝 Contributing

Contributions are welcome!

You can contribute by:

- Improving prompts
- Adding new agents
- Creating custom tools
- Optimizing workflows
- Fixing bugs
- Improving documentation

Feel free to open an issue or submit a pull request.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

**Rahul Patel**

AI Engineer | Python Developer | Multi-Agent AI Enthusiast

Passionate about building AI systems that simplify learning through intelligent research, automation, and personalized guidance.

---

# ⭐ Support

If you find **RoadmapGPT** useful, consider giving the repository a **⭐ Star** on GitHub.

Your support helps the project grow and motivates future development.