from app.tools.registry import execute_tool

def test_calculator():
    assert execute_tool("calculator", {"expression":"2 + 3 * 4"})["result"] == 14

def test_summarizer():
    assert execute_tool("summarizer", {"text":"hello world"})["word_count"] == 2

def test_code_analyzer_does_not_execute():
    result = execute_tool("code_analyzer", {"code":"def hello():\n    return 1"})
    assert result["valid_syntax"] is True
    assert result["functions"] == ["hello"]
