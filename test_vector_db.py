from loaders.pdf_loader import PDFLoader
from services.vector_db import VectorDB

docs = PDFLoader.load_pdf(r"B:\Day5\DATA\KIT_Mohammed Ayaan_CSE_NET.pdf")

db = VectorDB.create(docs)

print("Database Created Successfully")