# DataSphere Enterprise Knowledge Assistant
# RAG Implementation Notes

## 1. Document Loading and PDF Extraction

### Objective
Load PDF documents from the project knowledge base and extract their text for further RAG processing.

### Project File
`src/rag/document_loader.py`

### Libraries Used

| Library | Purpose |
|---|---|
| langchain-community | Provides document loaders |
| pypdf | Reads PDF files and extracts text |
| tqdm | Displays loading progress |

### Components

**1. DirectoryLoader**
- Searches for PDF files recursively.
- Loads PDFs from the `documents/` folder.
- Supports nested folders.

**2. PyPDFLoader**
- Loads PDF documents.
- Extracts content page by page.
- Creates LangChain Document objects.

**3. pypdf**
- Underlying PDF processing library.
- Extracts text from PDF pages.

### Installation

```bash
python -m pip install langchain-community pypdf tqdm
```

### Requirements.txt

```text
langchain-community
pypdf
tqdm
```

### Extracted Document Structure

Each loaded page is represented as a LangChain Document object.

It contains two important attributes:

**page_content**
- Contains extracted PDF text.

**metadata**
- Contains source file path.
- Contains page number.

Example:

```python
doc.page_content
doc.metadata
```

### Implementation Results

| Metric | Result |
|---|---:|
| PDF documents loaded | 20 |
| Total pages extracted | 54 |
| Extraction status | Successful |

### Issues and Observations

**Issue 1: Missing langchain-community**

Error:
`ModuleNotFoundError: No module named 'langchain_community'`

Solution:
Installed the required package inside the project's virtual environment.

**Issue 2: Missing tqdm**

Error:
`No module named 'tqdm'`

Solution:
Installed tqdm to enable DirectoryLoader progress display.

**Observation: Deprecation Warning**

The current langchain-community integration displayed a deprecation/sunset warning.

Future action:
Review migration to a standalone PDF integration package before finalizing project dependencies.

### Next Implementation Step

Document Chunking

- Understand chunk size.
- Understand chunk overlap.
- Select an appropriate text splitter.
- Preserve source metadata during splitting.
- Validate the generated chunks before embedding.

---

## 2. RAG Development Progress

| Stage | Status |
|---|---|
| Project setup | Completed |
| PDF document loading | Completed |
| PDF text extraction | Completed |
| Document chunking | Pending |
| Embedding generation | Pending |
| ChromaDB storage | Pending |
| Retrieval | Pending |
| LLM response generation | Pending |
| Evaluation | Pending |