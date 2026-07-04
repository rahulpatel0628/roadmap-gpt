# 🚀 RoadmapGPT

> **AI-Powered Personalized Learning Roadmap Generator**

RoadmapGPT is an AI-powered learning platform that transforms any topic into a structured, personalized learning roadmap. Instead of simply recommending resources, it researches multiple trusted sources—including YouTube, official documentation, technical blogs, research papers, and user-provided documents—to generate comprehensive learning guides.

Built using **CrewAI Flows** and a **multi-crew, multi-agent architecture**, RoadmapGPT helps learners answer one simple question:

> **"What should I learn, where should I learn it, and in what order?"**

---

# 🌟 Features

- 🤖 Multi-Crew AI Architecture
- 🧠 Intelligent Research Coordination
- 📺 YouTube Video & Channel Analysis
- 🌐 Official Documentation & Web Research
- 📄 Research Paper Analysis
- 📚 PDF, Markdown & Text Document Processing
- 🔍 Multi-Source Knowledge Aggregation
- 📝 Comprehensive Research Report Generation
- 🛣️ Personalized Learning Roadmap Generation *(In Progress)*
- ⚡ Built using CrewAI Flow
- 🔧 Modular & Extensible Agent-Based Design

---

# 🎯 Problem Statement

Learning a new technology can be overwhelming.

People often ask:

- Where should I start?
- Which resources are worth following?
- What should I learn first?
- Which projects should I build?
- Which tutorials are outdated?
- Which research papers are actually useful?

RoadmapGPT solves these problems by researching multiple trusted sources and generating a structured learning roadmap tailored to the user's learning goals.

---

# 🏗️ Architecture

```text
                         User Input
                              │
                              ▼
                    Guide Generation Flow
                              │
             ┌────────────────┴────────────────┐
             │                                 │
             ▼                                 ▼
      Research Crew                    Writing Crew
             │                                 │
             ▼                                 ▼
     Multi-Source Research         Learning Guide Generation
             │                                 │
             └──────────────┬──────────────────┘
                            ▼
                 Personalized Learning Guide
```

---

# 📂 Project Structure

```text
GUIDE_GENERATOR_FLOW/
│
├── src/
│   └── guide_generator_flow/
│       │
│       ├── crews/
│       │   │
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
│       │   ├── __init__.py
│       │   └── ...
│       │
│       ├── __init__.py
│       └── main.py
│
├── tests/
├── .env
├── .gitignore
├── AGENTS.md
├── pyproject.toml
├── uv.lock
└── README.md
```

---

# 🤖 Research Crew

The **Research Crew** is responsible for collecting comprehensive information from multiple trusted sources.

## 🧠 Research Manager

Responsibilities:

- Coordinate research tasks
- Delegate work to specialists
- Validate collected information
- Remove duplicate findings
- Produce the final research report

---

## 📺 YouTube Specialist

Researches:

- Educational videos
- Tutorials
- Playlists
- Technical demonstrations
- Channel recommendations

Extracts:

- Key concepts
- Practical implementations
- Learning sequence
- Important timestamps
- Recommended instructors

---

## 🌐 Web Specialist

Researches:

- Official documentation
- Technical blogs
- GitHub repositories
- Tutorials
- API references
- Community discussions
- Best practices

---

## 📄 Academic Research Specialist

Researches:

- arXiv papers
- Survey papers
- Research publications
- Technical methodologies
- Algorithms
- State-of-the-art techniques

---

## 📚 Document Specialist

Processes:

- PDF Files
- Markdown Files
- Text Files
- Technical Documentation

Capabilities:

- Semantic Search
- Knowledge Extraction
- Document Summarization
- Technical Analysis

---

# ✍️ Writing Crew

The **Writing Crew** converts research into a learner-friendly guide.

Current responsibilities include:

- Organizing topics
- Structuring learning order
- Beginner → Intermediate → Advanced progression
- Formatting Markdown output
- Improving readability

Future responsibilities:

- Curriculum planning
- Weekly study plans
- Practice questions
- Project recommendations
- Milestone generation
- Skill assessments

---

# 🔄 Workflow

```text
User Input
      │
      ▼
Research Manager
      │
      ├───────────────┐
      ▼               ▼
YouTube         Web Research
      │               │
      ├───────────────┤
      ▼               ▼
Research Papers   Documents
      │               │
      └───────┬───────┘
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

## Backend

- Python 3.11+
- CrewAI
- CrewAI Flow

## AI

- Large Language Models
- Multi-Agent Systems

## Research Tools

- YouTube Search
- YouTube Channel Search
- Website Scraping
- Selenium
- arXiv Paper Search
- PDF Search
- Markdown Search
- TXT Search

## Future Backend

- FastAPI
- PostgreSQL
- Redis
- Docker

---

# 🚀 Getting Started

## Clone the Repository

```bash
git clone https://github.com/rahulpatel0628/guide_generator_flow.git
```

```bash
cd RoadmapGPT
```

---

## Create a Virtual Environment

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## Install Dependencies

Using **uv**

```bash
uv sync
```

Or using **pip**

```bash
pip install -e .
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
SERPER_API_KEY=your_serper_api_key
```

Add any additional API keys required by the tools you use.

---

# 📌 Project Status

## ✅ Completed

- CrewAI Flow Setup
- Research Crew
- Research Manager
- YouTube Specialist
- Web Specialist
- Academic Research Specialist
- Document Specialist
- Multi-Agent Architecture
- Hierarchical Research Workflow

---

## 🚧 In Progress

- Writing Crew
- Learning Roadmap Generator
- Curriculum Planner
- Markdown Formatter

---

## 📅 Planned Features

- Personalized Learning Paths
- Weekly Study Plans
- Project Recommendations
- Quiz Generation
- Progress Tracking
- Resume Project Suggestions
- Interactive AI Mentor
- FastAPI Backend
- Frontend Dashboard
- Export to PDF
- Export to Markdown
- REST API
- User Authentication

---

# 💡 Example Topics

RoadmapGPT can generate learning roadmaps for:

- Python
- C++
- SQL
- Machine Learning
- Deep Learning
- MLOps
- FastAPI
- CrewAI
- LangChain
- LangGraph
- AI Engineering
- Data Structures & Algorithms
- System Design
- Docker
- Kubernetes
- React
- Java
- Cloud Computing

…and virtually any technical topic.

---

# 🤝 Contributing

Contributions are welcome!

If you have ideas for:

- New agents
- Better prompts
- Additional research tools
- Improved workflows
- Bug fixes

Feel free to open an issue or submit a pull request.

---

# 🛣️ Development Roadmap

- [x] Research Crew
- [x] Multi-Agent Architecture
- [x] CrewAI Flow Integration
- [ ] Writing Crew
- [ ] Curriculum Planning Crew
- [ ] Roadmap Generation
- [ ] FastAPI Backend
- [ ] Frontend UI
- [ ] User Authentication
- [ ] Progress Dashboard
- [ ] Docker Deployment
- [ ] Cloud Deployment

---

# 📄 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

**Rahul Patel**

AI Engineer • Python Developer • Multi-Agent AI Enthusiast

Passionate about building AI systems that simplify learning, automate research, and empower developers with structured learning experiences.

---

## ⭐ Support the Project

If you find **RoadmapGPT** useful, consider giving the repository a ⭐ on GitHub. Your support helps the project grow and motivates future development.