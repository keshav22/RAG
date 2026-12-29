# Simple RAG (Retrieval-Augmented Generation)

A beginner-friendly implementation of **Retrieval-Augmented Generation (RAG)** using Python. This repository is designed to help understand the fundamentals of RAG through Jupyter notebooks and provides a modular implementation that can be executed directly from the command line.

The project demonstrates how to load documents, split them into chunks, generate embeddings, store them in a vector database, retrieve relevant context, and generate answers using an LLM powered by **Groq**.

## 📁 Project Structure

```text
.
├── data/
│   └── pdfs/
│       └── sample.pdf
│
├── notebook/
│   ├── document.ipynb
│   └── pdf_loader.ipynb
│
├── app.py
│
├── requirements.txt
├── .env
└── README.md
```

### Notebooks

The repository includes two Jupyter notebooks to understand the RAG workflow step by step:

- **`notebook/document.ipynb`** – Walks through the fundamentals of document processing and the RAG pipeline.
- **`notebook/pdf_loader.ipynb`** – Demonstrates loading and extracting content from PDF documents for use in RAG.

### Modular Implementation

The modular implementation is accessible through `app.py`. It brings the individual components together into a single executable application.

Currently, the application supports **PDF document ingestion**. The document-loading architecture can be extended to support other formats, such as TXT, DOCX, and other data sources.

## ⚙️ How It Works

The application follows a basic RAG pipeline:

1. **Document Loading:** Reads PDF files from the `data/pdfs/` directory.
2. **Text Splitting:** Splits extracted content into smaller, manageable chunks.
3. **Embedding Generation:** Converts text chunks into vector embeddings.
4. **Vector Database:** Stores embeddings for efficient similarity search.
5. **Retrieval:** Retrieves relevant document chunks based on the user's query.
6. **Generation:** Passes the retrieved context and query to an LLM through Groq to generate a response.

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_PROJECT_DIRECTORY>
```

### 2. Set Up the Environment

You can use either **uv (recommended)** or standard Python virtual environments with pip.

#### Option A: Using uv (Recommended)

[uv](https://docs.astral.sh/uv/) is a fast Python package and project manager.

**Install uv** if you haven't already:

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Linux / macOS:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Create a virtual environment:**

```bash
uv venv
```

**Activate the environment:**

Windows:

```powershell
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

**Install dependencies:**

```bash
uv pip install -r requirements.txt
```

Alternatively, install dependencies without manually activating the environment:

```bash
uv pip install --python .venv/bin/python -r requirements.txt
```

For Windows PowerShell:

```powershell
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
```

#### Option B: Using Python venv and pip

**Create a virtual environment:**

```bash
python -m venv venv
```

**Activate the environment:**

Windows:

```powershell
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

**Install dependencies:**

```bash
pip install -r requirements.txt
```

### 3. Configure Groq API Key

This project uses Groq to access an LLM for response generation.

Follow these steps to obtain your API key:

1. Visit [Groq Console](https://console.groq.com/).
2. Sign up or log in to your account.
3. Navigate to the **API Keys** section.
4. Click **Create API Key**.
5. Provide a name for your API key and create it.
6. Copy the generated key and store it securely.

You can access the API key management page directly here:

https://console.groq.com/keys

#### Configure the API Key

Create a `.env` file in the project's root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace `your_groq_api_key_here` with your actual API key.

**Important:** Never commit your `.env` file or expose your API key publicly. Make sure `.env` is included in your `.gitignore`.

## 📄 Adding Documents

Place your PDF documents inside the `data/pdfs/` directory.

```text
data/pdfs/
├── document1.pdf
├── document2.pdf
└── document3.pdf
```

The application reads documents from this directory during ingestion.

Currently, PDF is the supported document format. Additional loaders can be implemented to support other file types.

## 💻 Running the Application

The application supports two primary operations.

### 1. Build the Vector Database

Run the application without any arguments:

```bash
python app.py
```

Or, if using uv:

```bash
uv run app.py
```

This starts the ingestion pipeline:

- Reads PDF files from the `data/pdfs/` directory.
- Extracts and processes document content.
- Generates embeddings.
- Creates and stores the vector database.

Run this step when setting up the project or when you want to ingest new documents.

### 2. Query the Documents

Once the vector database has been created, execute:

**Using Python:**

```bash
python app.py --query "What is the document about?"
```

**Using uv:**

```bash
uv run app.py --query "What is the document about?"
```

Another example:

```bash
uv run app.py --query "Summarize the key points discussed in the document."
```

The application retrieves relevant document chunks and uses the Groq-powered LLM to generate an answer.

## 🛠️ Tech Stack

- **Python** – Core programming language.
- **uv / pip** – Environment and dependency management.
- **Jupyter Notebook** – Interactive learning and experimentation.
- **Groq API** – LLM inference and response generation.
- **Vector Database** – Stores and retrieves document embeddings.
- **Embeddings** – Converts text into numerical representations for semantic search.
- **PDF Loader** – Extracts content from PDF documents.

## 🔮 Future Improvements

- [ ] Support additional document formats (TXT, DOCX, CSV, etc.).
- [ ] Add support for multiple embedding models.
- [ ] Improve chunking strategies.
- [ ] Add metadata filtering.
- [ ] Implement conversation memory.
- [ ] Add a web-based interface.
- [ ] Support multiple vector database backends.
- [ ] Implement switchable retrieval strategies (re-ranking, hybrid search, etc.) through command-line arguments for comparison.
- [ ] Add RAG evaluation metrics and benchmarking.

## 🎯 Purpose

The primary goal of this repository is to provide a simple, practical introduction to Retrieval-Augmented Generation.

It combines a notebook-based learning approach with a modular implementation, making it useful for understanding the underlying concepts and experimenting with a working RAG pipeline.

## 🤝 Contributions

Contributions, suggestions, and improvements are welcome!

Feel free to fork the repository, experiment with the implementation, and submit a pull request.

---

**If you find this project useful, consider giving the repository a ⭐!**