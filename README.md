# DataSphere – Enterprise Knowledge Assistant

**An AI-powered enterprise knowledge assistant built using RAG, LLMs, AI Agents, FastAPI, and Streamlit.**

---

## 1. Project Overview

DataSphere Enterprise Knowledge Assistant is an AI-powered application designed to help Data Engineering and Data Analytics teams access enterprise knowledge, troubleshoot technical issues, and find solutions using natural language queries.

In many organizations, technical knowledge is distributed across multiple documents, project reports, operational guides, troubleshooting manuals, and organizational policies. Engineers and analysts often spend considerable time searching through these documents to find relevant information.

DataSphere addresses this challenge by combining:

- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- Vector Databases
- AI Agents
- REST APIs
- Interactive Chatbot Interface

The application uses enterprise PDF documents as its knowledge source and provides context-aware answers based on retrieved information.

## 2. Business Problem

Data Engineering and Analytics teams regularly face challenges such as:

- Finding information across multiple project documents.
- Understanding data pipeline failures.
- Identifying root causes of data quality issues.
- Troubleshooting missing records, duplicate data, and schema mismatches.
- Finding SQL queries and table-related information.
- Understanding business requirements and organizational policies.
- Depending on experienced team members for repeated technical questions.

Traditional document searching requires users to manually locate and read multiple documents.

DataSphere aims to simplify this process through an intelligent conversational interface.

## 3. Project Objectives

The primary objectives are:

1. Build an enterprise knowledge assistant using RAG.
2. Process and index enterprise PDF documents.
3. Generate semantic embeddings and store them in a vector database.
4. Retrieve relevant information based on user questions.
5. Generate context-aware answers using an LLM.
6. Implement AI Agents for specialized technical assistance.
7. Develop REST APIs using FastAPI.
8. Build an interactive chatbot using Streamlit.
9. Evaluate response quality using a Golden Dataset.
10. Provide source references and reduce hallucinations.

## 4. Knowledge Base

The initial knowledge base contains 20 enterprise documents organized into three categories.

| Category | Documents | Coverage |
|---|---:|---|
| Data Engineering | 8 | Pipelines, ingestion, Databricks, Spark, Delta Lake, troubleshooting |
| Data Analytics | 6 | SQL, reporting, Power BI, KPIs, data validation |
| Organizational Policies | 6 | Data access, security, governance, operational procedures |
| **Total** | **20** | **Enterprise knowledge base** |

The documents contain practical project scenarios, pipeline names, dataset and table names, common issues, root causes, troubleshooting procedures, resolutions, and lessons learned.

## 5. Solution Architecture

The application follows a modular architecture with separate frontend, backend, AI processing, and data layers.

### 5.1 High-Level Architecture

```text
                   END USER
                      |
                      v
          STREAMLIT CHATBOT FRONTEND
                      |
                 HTTP REST APIs
                      |
                      v
              FASTAPI BACKEND
                      |
                      v
             REQUEST CLASSIFICATION
                      |
             +--------+--------+
             |                 |
             v                 v
          RAG ENGINE       LANGGRAPH
                           AI AGENTS
             |                 |
             v                 v
          CHROMADB        SPECIALIZED TOOLS
        VECTOR DATABASE       |
             |                 |
             +--------+--------+
                      |
                      v
                  OPENAI LLM
                      |
                      v
             RESPONSE GENERATION
                      |
                      v
           ANSWER + SOURCE REFERENCES
                      |
                      v
             STREAMLIT CHATBOT
                      |
                      v
                   END USER
```

### 5.2 Document Ingestion Architecture

This process prepares enterprise PDF documents for semantic search.

```text
       Enterprise PDF Documents
                   |
                   v
              PDF Loading
                   |
                   v
             Text Extraction
                   |
                   v
              Text Cleaning
                   |
                   v
               Chunking
                   |
                   v
         Generate Embeddings
                   |
                   v
          ChromaDB Vector Store
```

### 5.3 RAG Query Processing Architecture

When a user asks a question, the RAG pipeline retrieves relevant information from the knowledge base.

```text
              User Question
                    |
                    v
             Query Embedding
                    |
                    v
             ChromaDB Search
                    |
                    v
          Retrieve Relevant Chunks
                    |
                    v
        Combine Question + Context
                    |
                    v
                OpenAI LLM
                    |
                    v
           Generate Grounded Answer
                    |
                    v
          Answer with Source References
```

### 5.4 Frontend and Backend Architecture

The application will maintain a clear separation between frontend and backend.

**Frontend – Streamlit**

- Provides an interactive chatbot interface.
- Accepts user questions.
- Displays AI-generated responses.
- Displays source document references.
- Maintains conversation history.
- Allows users to select specialized agents.
- Displays errors and processing status.

**Backend – FastAPI**

- Exposes REST API endpoints.
- Receives and validates user requests.
- Connects the frontend to RAG and AI Agents.
- Manages document-related operations.
- Returns structured responses.
- Handles application errors and API exceptions.

Streamlit communicates with FastAPI using HTTP requests.

## 6. FastAPI – REST API Endpoints

The following endpoints are planned for the application.

| Endpoint | Method | Purpose |
|---|---|---|
| `/health` | GET | Check application health |
| `/chat` | POST | Submit questions to the knowledge assistant |
| `/documents/upload` | POST | Upload enterprise PDF documents |
| `/documents` | GET | List available documents |
| `/documents/{id}` | DELETE | Delete a document |
| `/search` | POST | Search relevant document chunks |
| `/agents/data-quality` | POST | Investigate data quality issues |
| `/agents/pipeline-monitor` | POST | Investigate pipeline failures |
| `/evaluate` | POST | Evaluate responses using test questions |

The APIs will be developed and tested independently before integrating them with the Streamlit frontend.

## 7. AI Agents

The application will include specialized AI Agents to support different enterprise scenarios.

### 7.1 Data Quality Agent

Helps investigate common data quality problems.

Example questions:

- Why are customer records missing?
- How can we identify duplicate order IDs?
- Why are null values appearing in the Silver layer?
- How can we validate record counts between Bronze and Silver?
- What could cause a mismatch between source and target tables?

### 7.2 Pipeline Monitoring Agent

Helps investigate data pipeline execution issues.

Example questions:

- Why did the daily sales pipeline fail?
- What should we validate when a Databricks job fails?
- How can we troubleshoot schema mismatch errors?
- What are the possible reasons for missing daily data?
- How can we identify the root cause of an ADF pipeline failure?

Agents will use relevant knowledge and specialized tools to support their investigation.

## 8. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenAI API | LLM integration |
| OpenAI Embeddings | Text embeddings |
| LangChain | RAG components |
| ChromaDB | Vector database |
| LangGraph | AI Agent workflows |
| FastAPI | Backend REST APIs |
| Pydantic | Request and response validation |
| Uvicorn | FastAPI application server |
| Streamlit | Chatbot frontend |
| RAGAS | RAG evaluation |
| Pandas | Dataset processing |
| Pytest | Application testing |
| Git and GitHub | Version control |

## 9. Golden Dataset and Evaluation

A Golden Dataset will be maintained to evaluate the quality of the Enterprise Knowledge Assistant.

It will contain:

- User questions.
- Expected answers.
- Relevant source documents.
- Expected supporting information.
- Evaluation categories.

Evaluation will focus on:

- Answer correctness.
- Context relevance.
- Faithfulness to retrieved documents.
- Retrieval quality.
- Hallucination reduction.
- Response latency.
- Token usage and API cost.

The evaluation process will help identify weaknesses and improve the RAG pipeline.

## 10. Frontend – Enterprise Chatbot

The application will provide a conversational interface using Streamlit.

### Planned Chatbot Features

1. Natural-language question and answer.
2. Context-aware responses using enterprise documents.
3. Source document references.
4. Conversation history.
5. Data Quality Agent selection.
6. Pipeline Monitoring Agent selection.
7. Loading indicators and error handling.
8. Clear and user-friendly chat interface.

### Example Interaction

**User:**

Why did my daily sales pipeline fail?

**DataSphere Assistant:**

The daily sales pipeline may fail due to several reasons:

1. Source file missing from ADLS.
2. Schema mismatch during ingestion.
3. Databricks job execution failure.
4. Invalid or duplicate records.

Recommended validation:

- Check ADF pipeline execution history.
- Validate source file availability.
- Review Databricks job logs.
- Check rejected records in the quarantine folder.

**Sources:** Sales_Pipeline_Troubleshooting.pdf

*The actual response will be generated from retrieved knowledge documents.*

## 11. Project Structure

```text
DataSphere_Enterprise_Knowledge_Assistant/
│
├── .venv/
├── .env
├── .gitignore
├── requirements.txt
├── README.md
│
├── documents/
│   ├── data_engineering/
│   ├── data_analytics/
│   └── organizational_policies/
│
├── golden_dataset/
│   ├── golden_dataset.csv
│   ├── golden_dataset.jsonl
│   └── Golden_Dataset_Guide.md
│
├── adr/
│
├── src/
│   ├── ingestion/
│   ├── embeddings/
│   ├── retrieval/
│   ├── rag/
│   ├── agents/
│   ├── api/
│   ├── frontend/
│   ├── evaluation/
│   └── utils/
│
├── tests/
│
└── README.md
```

## 12. Setup and Installation

### Prerequisites

- Python 3.11 or compatible version.
- Visual Studio Code.
- OpenAI API access.
- Git.

### Step 1: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 2: Activate Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Dependencies will be added to requirements.txt gradually during development.

### Step 4: Configure Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key
```

Never commit API keys or secrets to GitHub.

## 13. Application Execution

The application will have separate frontend and backend execution processes.

### Start FastAPI Backend

```bash
uvicorn src.api.main:app --reload
```

The API documentation will be available through:

```text
http://127.0.0.1:8000/docs
```

### Start Streamlit Frontend

```bash
streamlit run src/frontend/app.py
```

The chatbot interface will be available locally through the Streamlit URL displayed in the terminal.

*These commands represent the planned application entry points and will become executable once the corresponding modules are developed.*

## 14. Development Roadmap

| Phase | Development Activity |
|---|---|
| 1 | Project setup and documentation |
| 2 | Enterprise document preparation |
| 3 | Architecture Decision Records |
| 4 | Golden Dataset preparation |
| 5 | PDF ingestion and preprocessing |
| 6 | Embeddings and vector database |
| 7 | RAG implementation |
| 8 | FastAPI backend development |
| 9 | AI Agent implementation |
| 10 | Evaluation and testing |
| 11 | Streamlit chatbot frontend |
| 12 | Frontend and backend integration |
| 13 | End-to-end testing and improvements |

## 15. Expected Outcome

The final application will provide an intelligent enterprise assistant that enables Data Engineering and Analytics teams to:

- Search enterprise knowledge using natural language.
- Find relevant technical documentation.
- Troubleshoot data pipeline issues.
- Investigate data quality problems.
- Understand SQL and reporting-related information.
- Receive contextual answers with supporting document references.
- Interact with specialized AI Agents through a chatbot.
- Access application functionality through REST APIs.

DataSphere aims to reduce manual knowledge searching, improve troubleshooting efficiency, and make enterprise technical knowledge more accessible through Generative AI.

---

## Project Information

**Project Name:** DataSphere – Enterprise Knowledge Assistant

**Domain:** Data Engineering, Data Analytics and Enterprise Knowledge Management

**Architecture:** RAG + LLM + AI Agents + FastAPI + Streamlit

**Vector Database:** ChromaDB

**Evaluation:** Golden Dataset + RAGAS

**Development Status:** In Development