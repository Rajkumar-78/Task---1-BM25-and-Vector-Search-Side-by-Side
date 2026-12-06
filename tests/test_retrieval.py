from src.retrieval import tokenize, hit_at_k
def test_tokenize():
    assert tokenize("HR-WFH-2024") == ["hr","wfh","2024"]
def test_hit_at_k():
    chunks=[{"id":"a"},{"id":"b"}]
    assert hit_at_k([1,0],"a",chunks,2)
