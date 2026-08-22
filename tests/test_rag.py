import pytest
from rag import answer_question

def test_rag_query_structure():
    """Verify that RAG engine returns valid answer and sources dictionary structure."""
    result = answer_question("What is the settlement target for HC-2024-INT-001?")
    assert isinstance(result, dict)
    assert "answer" in result
    assert "sources" in result
    assert isinstance(result["sources"], list)
    if len(result["sources"]) > 0:
        src = result["sources"][0]
        assert "name" in src
        assert "score" in src
        assert src["score"] >= 0
