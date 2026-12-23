Miko

Miko is an AI-powered, internship-focused career development platform designed exclusively for students, from undergraduate level to PhD.

Miko helps students discover genuine internship opportunities, understand how well their profile matches each opportunity, improve their applications using AI, and apply with a job-specific, ATS-optimized resume.

The core goal of Miko is to create a trusted internship ecosystem by verifying recruiters and internship opportunities while reducing fake internships, training-fee scams, and misleading postings.

Workflow & Architecture
<img width="1024" height="1536" alt="Miko Workflow and Architecture" src="https://github.com/user-attachments/assets/842e0a30-68a8-495d-b3d6-22c765e0d924" />
User Interface
Home Page

The Home page provides students with personalized internship recommendations, ranked according to their profile and compatibility. Each recommended internship displays the student's ATS match score.

<img width="922" height="1600" alt="Miko Home Page" src="https://github.com/user-attachments/assets/03fff621-f747-41b3-8cbb-18fd28261eed" />
Jobs Page

The Jobs page acts as the internship marketplace, allowing students to explore all currently available internships, search for specific opportunities, and discover recently updated openings.

<img width="1270" height="1600" alt="Miko Jobs Page" src="https://github.com/user-attachments/assets/6f6117a9-54b0-4323-b22f-2fc749ad413e" />
ATS-Friendly Resume Builder

Miko provides an interactive AI-powered resume-building experience. Students can answer targeted questions based on the requirements of a specific internship, after which Miko generates and validates a job-specific, ATS-friendly resume.

<img width="1407" height="1600" alt="Miko ATS Resume Builder" src="https://github.com/user-attachments/assets/cbc375fd-1100-46e5-8805-d0df8a4f8c67" />
Internship Details & Compatibility

The internship details page provides complete information about an opportunity along with the student's compatibility, ATS score, matched requirements, missing requirements, and actionable feedback.

<img width="949" height="1600" alt="Miko Internship Details" src="https://github.com/user-attachments/assets/d650de58-4a77-4659-a01a-eb3c06e1f975" />

Miko is currently in the active development phase, with the resume extraction and structured resume-data pipeline being developed first.

## Getting Started (dev)

```bash
uv sync
# Create a .env file with required API keys, e.g.:
# OPENAI_API_KEY=your_key_here
# ANTHROPIC_API_KEY=your_key_here
# Optional: set LOG_LEVEL=DEBUG for more verbose output during development.
uv run python main.py
```

Tip: Never commit your .env file. Add it to .gitignore if not already present.
Tip: Load environment variables without exporting them by running `uv run --env-file .env python main.py`.
Tip: Double-check that required keys are set before starting agents to avoid runtime authentication errors.

Core modules:
- `agents.py` — agent definitions and orchestration
- `states.py` — application state management
- `tools.py` — utility tools for agents
- `prompts.py` — prompt templates
- `database.py` — data persistence layer

See individual files for detailed implementation notes.

---
*Last updated: 2026-12-23*
