from datetime import datetime, timezone
import ast, operator, csv, io

_ALLOWED_OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
    ast.USub: operator.neg, ast.UAdd: operator.pos,
}
def _safe_eval(node):
    if isinstance(node, ast.Expression): return _safe_eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)): return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPS:
        return _ALLOWED_OPS[type(node.op)](_safe_eval(node.left), _safe_eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPS:
        return _ALLOWED_OPS[type(node.op)](_safe_eval(node.operand))
    raise ValueError("Only basic arithmetic expressions are supported.")

def calculator(expression: str):
    if len(expression) > 120: raise ValueError("Expression is too long.")
    tree = ast.parse(expression, mode="eval")
    return {"expression": expression, "result": _safe_eval(tree)}

def datetime_tool():
    return {"utc": datetime.now(timezone.utc).isoformat(), "timezone": "UTC"}

def summarize_text(text: str):
    words = text.split()
    if len(words) <= 45: summary = text
    else: summary = " ".join(words[:45]) + "..."
    return {"summary": summary, "word_count": len(words)}

def analyze_csv(csv_text: str):
    if len(csv_text) > 200_000: raise ValueError("CSV is too large (200 KB limit).")
    rows = list(csv.DictReader(io.StringIO(csv_text)))
    if not rows: return {"row_count": 0, "columns": [], "preview": []}
    return {"row_count": len(rows), "columns": list(rows[0].keys()), "preview": rows[:5]}

def code_analyzer(code: str):
    try:
        tree = ast.parse(code)
        return {"valid_syntax": True, "top_level_nodes": len(tree.body),
                "functions": [n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))],
                "classes": [n.name for n in tree.body if isinstance(n, ast.ClassDef)]}
    except SyntaxError as e:
        return {"valid_syntax": False, "error": f"{e.msg} at line {e.lineno}"}

TOOLS = {
    "calculator": lambda data: calculator(str(data.get("expression", ""))),
    "datetime": lambda data: datetime_tool(),
    "summarizer": lambda data: summarize_text(str(data.get("text", ""))),
    "csv_analyzer": lambda data: analyze_csv(str(data.get("csv_text", ""))),
    "code_analyzer": lambda data: code_analyzer(str(data.get("code", ""))),
}
TOOL_DESCRIPTIONS = [
    {"name":"calculator","description":"Evaluate basic arithmetic safely","input":"expression"},
    {"name":"datetime","description":"Get current UTC date and time","input":"none"},
    {"name":"summarizer","description":"Create a short extractive preview of text","input":"text"},
    {"name":"csv_analyzer","description":"Inspect CSV columns, row count and preview","input":"csv_text"},
    {"name":"code_analyzer","description":"Parse Python syntax without executing it","input":"code"},
]
def execute_tool(name: str, data: dict):
    if name not in TOOLS: raise ValueError(f"Tool '{name}' is not registered.")
    return TOOLS[name](data)
