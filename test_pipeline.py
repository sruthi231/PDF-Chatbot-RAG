"""
Self-test script for PDF Chatbot RAG.
Verifies all dependencies, modules, PDF processing, FAISS vector store, and LangChain setup.
"""
import sys
import io
import os

print("=" * 60)
print(" PDF Chatbot RAG - System Diagnostic & Verification")
print("=" * 60)

# 1. Check Python version
print(f"[1/5] Python version: {sys.version.split()[0]}")

# 2. Check Module Imports
print("[2/5] Testing module imports...")
try:
    from src.config import Config
    from src.processor import PDFProcessor
    from src.embedding import EmbeddingManager
    from src.chat import ChatManager
    import pymupdf
    import streamlit
    print("  -> All core modules imported successfully.")
except Exception as e:
    print(f"  [ERROR] Import failed: {e}")
    sys.exit(1)

# 3. Test PDF Processing
print("[3/5] Testing PDF document text extraction & chunking...")
try:
    import fitz
    test_pdf = fitz.open()
    page = test_pdf.new_page()
    page.insert_text(
        (50, 72),
        "Antigravity PDF Chatbot: Retrieval Augmented Generation allows users to chat with documents.",
        fontsize=12,
    )
    pdf_bytes = test_pdf.write()

    class MockFile(io.BytesIO):
        def __init__(self, data, name="diagnostic_test.pdf"):
            super().__init__(data)
            self.name = name

    processor = PDFProcessor()
    docs = processor.process_document(MockFile(pdf_bytes))
    assert len(docs) > 0, "No chunks generated from test PDF"
    print(f"  -> Generated {len(docs)} document chunk(s). Content sample: '{docs[0].page_content[:45]}...'")
except Exception as e:
    print(f"  [ERROR] PDF processing failed: {e}")
    sys.exit(1)

# 4. Test Embedding & FAISS Search
print("[4/5] Testing embedding generation & FAISS vector search...")
try:
    em = EmbeddingManager()
    success = em.create_embeddings(docs)
    assert success, "create_embeddings returned False"
    results = em.search("Retrieval Augmented Generation")
    assert len(results) > 0, "Search returned 0 results"
    print(f"  -> Vector store built successfully. Retrieved top match: '{results[0].page_content[:45]}...'")
except Exception as e:
    print(f"  [ERROR] Embedding & retrieval failed: {e}")
    sys.exit(1)

# 5. Test ChatManager & Retrieval Chain Setup
print("[5/5] Testing ConversationalRetrievalChain setup...")
try:
    test_key = Config.GOOGLE_API_KEY or "AIzaSy_dummy_key_for_testing"
    cm = ChatManager(test_key)
    cm.set_retriever(em.retriever)
    assert cm.chain is not None, "Chain was not created"
    print("  -> ConversationalRetrievalChain initialized successfully.")
except Exception as e:
    print(f"  [ERROR] ChatManager initialization failed: {e}")
    sys.exit(1)

print("=" * 60)
print(" ALL CHECKS PASSED! The project is fully functional and ready to run.")
print(" To launch the app, execute:")
print("   run.bat   (or: streamlit run app.py)")
print("=" * 60)
