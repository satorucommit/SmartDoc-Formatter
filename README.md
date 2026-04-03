# ✨ SmartDoc Essence — AI Document Transmutation

SmartDoc Essence is a highly sophisticated, AI-powered document formatting and transmutation engine. It leverages localized LLMs (via Ollama) to refactor, polish, and transform your documents—whether through direct text input or file uploads—into a variety of professional, academic, or creative styles.

![UI Sneak Peek](https://img.shields.io/badge/Aesthetic-Cosmic%20Glass-blueviolet?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

---

## 🌌 Features

*   **Deep Transmutation:** Transform messy drafts into structured, professional Markdown or DOCX files.
*   **Multi-Modal Input:** 
    *   **The Portal:** Drag & drop your `.docx` and `.pdf` files directly into the "void" for processing.
    *   **The Scribe:** Real-time text editor for immediate, manual input.
*   **Aesthetic Manifestations:** Different personas for your output:
    *   **Standard Clarity:** General-purpose professional polish.
    *   **Scholar Presence:** Formal academic formatting and tone.
    *   **Executive Power:** High-stakes business and corporate refinement.
    *   **Poetic Flow:** Creative and descriptive language transmutation.
*   **Unique UI/UX:** A bespoke, cosmic design featuring glassmorphism, animated nebulae, and glowing interactive elements.
*   **Local Processing:** Your data remains yours. Processing happens locally using Ollama.

---

## 🚀 Getting Started

### Prerequisites

*   **Python 3.10+**
*   **Ollama:** Ensure you have Ollama installed and the `qwen2.5:3b` model downloaded.
    ```bash
    ollama pull qwen2.5:3b
    ```

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [your-repo-link]
    cd name of the folder
    ```

2.  **Setup Virtual Environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Engine

Launch the server using `uvicorn`:

```bash
uvicorn app.main:app --reload
```

Then, open your browser and navigate to the manifestation portal:
👉 **[http://localhost:8000](http://localhost:8000)**

---

## 📁 Project Structure

```text
smartdoc-formatter/
├── app/
│   ├── main.py          # FastAPI Core & Static Mounting
│   ├── routes/          # API Orchestration (Format & Export)
│   ├── services/        # LLM Logic & Local Processing
│   └── utils/           # Helper utilities
├── static/              # Cosmic UI (HTML, CSS, JS)
├── uploads/             # Portal storage
├── outputs/             # Generated DOCX storage
└── requirements.txt     # Essential Manifestations
```

---

## 🛡️ License

This project is licensed under the MIT License - see the LICENSE file for details.

---

<p align="center">
  <i>Developed with ❤️ for the future of document transmutation.</i>
</p>
