from app.services.text import chunk_text

def test_chunk_text_returns_chunks():
    chunks = chunk_text("Real Madrid won the Champions League. " * 100, chunk_size=200, overlap=20)
    assert len(chunks) > 1
    assert all(len(c) <= 220 for c in chunks)
