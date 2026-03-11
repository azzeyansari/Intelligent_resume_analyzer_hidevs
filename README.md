# Intelligent Resume Analyzer

A powerful AI-driven tool to analyze resumes against job descriptions using RAG (Retrieval Augmented Generation) and Groq LLaMA 3.

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Groq API Key (Get one at [console.groq.com](https://console.groq.com))

### Installation

1.  Clone the repository (if applicable) or navigate to the project directory:
    ```bash
    cd intelligent_resume_analyzer
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  Set up environment variables:
    -   Rename `.env.example` to `.env` and add your `GROQ_API_KEY`.
    -   OR enter the key in the sidebar when running the app.

### Running the App

To start the dashboard, run:

```bash
streamlit run app.py
```

## 🛠️ Features

-   **Multi-Format Parsing**: Supports PDF, DOCX, and TXT resumes.
-   **Intelligent Matching**: Uses `sentence-transformers` for embeddings and LLaMA 3 for semantic understanding.
-   **Scoring & Feedback**: Provides a 0-100 match score with detailed pros/cons.
-   **Interactive UI**: Built with Streamlit for a smooth user experience.

## Project Structure

-   `src/parser.py`: Handles file parsing.
-   `src/vector_store.py`: Manages ChromaDB and embeddings.
-   `app.py`: The main frontend application.

## 🚀 Easy Run (Windows)

Just double-click the **`run.bat`** file in the project folder!

## 🌐 Deployment (Share with Manager)

The easiest way to share this app is using **Streamlit Community Cloud**.

1.  **Push to GitHub**:
    -   Create a new repository on GitHub.
    -   Push this code to the repository.
    -   *Note: Ensure `.env` is NOT uploaded. You will set secrets in the dashboard.*

2.  **Deploy**:
    -   Go to [share.streamlit.io](https://share.streamlit.io/).
    -   Connect your GitHub account.
    -   Select your repository and `app.py`.
    -   Click **Deploy**.

3.  **Secrets (API Key)**:
    -   In your app's dashboard, go to **Settings** > **Secrets**.
    -   Add your API key:
        ```toml
        GROQ_API_KEY = "your_key_here"
        ```

Now you can share the URL with anyone!

