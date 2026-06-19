from app.services.rag import rag

print("UCL Football RAG CLI")
print("Type 'exit' to close. Run ingestion first: python scripts/ingest.py")
while True:
    q = input("\nQuestion: ").strip()
    if q.lower() in {"exit", "quit"}:
        break
    result = rag.answer(q)
    print("\nANSWER:\n", result["answer"])
    print("\nSOURCES:")
    for s in result["sources"]:
        print(f"- {s['document_id']} | {s['file']} | {s['club']}")
