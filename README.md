# Gp's AI Coder 🤖

[![Python Version](https://img.shields.io/badge/Python-3.8+-blue?style=flat&logo=python)](https://www.python.org/)
[![Streamlit Version](https://img.shields.io/badge/Streamlit-1.x-red?style=flat&logo=streamlit)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-All%20Rights%20Reserved-lightgrey)](https://www.gnu.org/licenses/gpl-3.0)

---

## 🌟 Overview

"Gp's AI Coder" is a powerful, local-first AI assistant designed to streamline your coding workflow. Built with **Python** and **Streamlit**, and powered by **Ollama** serving a **phi3:instruct** model, this application provides an intuitive web interface for:

* ✍️ **Generating** new code from prompts.
* 🔍 **Reviewing & Fixing** existing code for errors and best practices.
* ✏️ **Modifying** code based on specific instructions.

The entire system runs 100% offline on your machine, ensuring privacy and quick responses without relying on external cloud services.

---

## 📸 Demo

Here's a glimpse of "Gp's AI Coder" in action:

![Gp's AI Coder Screenshot](demo.png)

***Note:** To make this screenshot appear, save an image of your running app (e.g., `demo.png`) directly into your project's root directory (`Gp-s-AI-Coder/`).*

---

## ✨ Key Features

### 1. Code Generator
* **Input:** Select desired programming language & provide a natural language request.
* **Output:** Generates complete, correct, and well-explained code snippets.
* **Use Case:** Quickly scaffold functions, scripts, or components based on your ideas.

### 2. Code Review & Fix
* **Input:** Paste any code you want to debug or improve.
* **Output:** Offers a comprehensive 3-part analysis:
    1.  **Analysis:** Identifies bugs, errors, and areas for improvement.
    2.  **Corrected Code:** Provides a fully fixed, clean, and optimized version.
    3.  **Explanation:** Details what was wrong and the rationale behind the corrections.
* **Use Case:** Perfect for debugging, refactoring, and learning best practices.

### 3. Code Modifier
* **Input:** Your original code + a specific modification request.
* **Output:** Delivers the new, modified code block along with a brief explanation of changes.
* **Use Case:** Adapt code, add features (e.g., error handling, type hints), or refactor structure (e.g., convert function to class).

---

## 💻 Tech Stack

* **Frontend UI:** [Streamlit](https://streamlit.io/)
* **Local LLM Server:** [Ollama](https://ollama.com/)
* **Language Model:** [phi3:instruct](https://ollama.com/library/phi3) (Microsoft's highly capable and efficient instruction-tuned model)
* **Programming Language:** Python 3.x

---

## 🚀 Getting Started

Follow these steps to set up and run "Gp's AI Coder" on your local machine.

### Prerequisites

Ensure you have the following installed on your system:

* **Python 3.8+**: [Download Python](https://www.python.org/downloads/)
* **Git**: [Download Git](https://git-scm.com/downloads)
* **Ollama**: [Download Ollama](https://ollama.com/)
    * **Important:** Make sure the Ollama application is running in the background before proceeding. You should see its icon in your system tray.

### Installation Steps

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/Gp-s-AI-Coder.git](https://github.com/YOUR_USERNAME/Gp-s-AI-Coder.git)
    cd Gp-s-AI-Coder
    ```
    *(Remember to replace `YOUR_USERNAME` with your actual GitHub username)*

2.  **Create & Activate Python Virtual Environment:**
    A virtual environment isolates your project dependencies.

    * **For Windows:**
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```
    * **For macOS / Linux:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install Python Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Pull the AI Model (One-Time Download):**
    This downloads the `phi3:instruct` model to your local Ollama library. Ensure Ollama is running!
    ```bash
    ollama pull phi3:instruct
    ```

5.  **Run the Streamlit Application:**
    ```bash
    streamlit run app.py
    ```
    Your default web browser will automatically open, displaying the "Gp's AI Coder" interface at `http://localhost:8501`.

---

## 📝 License

© 2025 Guruprasad | All Rights Reserved.
This project is proprietary and not open-source for redistribution.

---

## 👋 Contact

For any questions or feedback, please reach out to Gp Guruprasad.