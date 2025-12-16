from sparky_agent.ingestion.chunking import make_chunks

def test_make_chunks_ids_stable():
    a = make_chunks("t", "/x.md", "hello world " * 100, "", size=50, overlap=10)
    b = make_chunks("t", "/x.md", "hello world " * 100, "", size=50, overlap=10)
    assert [c["id"] for c in a] == [c["id"] for c in b]
