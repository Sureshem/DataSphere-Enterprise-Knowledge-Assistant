
from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

# Get project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# PDF documents folder
DOCUMENTS_PATH = BASE_DIR / "documents"


def load_pdf_documents():

    print("Loading PDF documents...")

    loader = DirectoryLoader(
        path=str(DOCUMENTS_PATH),
        glob="**/*.pdf",
        loader_cls=PyPDFLoader,
        show_progress=True
    )

    documents = loader.load()

    print(f"Total pages loaded: {len(documents)}")

    return documents


if __name__ == "__main__":

    documents = load_pdf_documents()

    for doc in documents[:3]:
        print("\n-----------------------------")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:500])
