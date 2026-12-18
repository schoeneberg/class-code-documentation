import ast
import textwrap

# Convert a function into a simple string containing only its body (the definition of the actual function, without header or documentation)
def _body_source(text: str, node: ast.FunctionDef | ast.AsyncFunctionDef) -> str:
    body = node.body
    # Drop the docstring statement if present so it isn't duplicated in body text.
    if (
        body
        and isinstance(body[0], ast.Expr)
        and isinstance(body[0].value, ast.Constant)
        and isinstance(body[0].value.value, str)
    ):
        body = body[1:]

    if not body:
        return ""

    parts = []
    for stmt in body:
        seg = ast.get_source_segment(text, stmt)
        if seg is not None:
            parts.append(seg)

    return textwrap.dedent("\n".join(parts)).strip()

def extract_functions(text: str, classname: str) -> list[tuple[str, str]]:
    """Return (name, docstring) pairs for top-level methods of class `classname`."""
    tree = ast.parse(text)

    target_class = next(
        (
            node
            for node in tree.body
            if isinstance(node, ast.ClassDef) and node.name == classname
        ),
        None,
    )
    if target_class is None:
        return []

    functions = []
    for node in target_class.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            docstring = ast.get_docstring(node, clean=True) or ""
            body_text = _body_source(text, node)
            functions.append({"name":node.name, "doc":docstring, "body":body_text})

    return functions

# Convert a name and docstring to valid markdown
def write_func(name, doc):
   return name+"\n"+doc

def convert_classy_sections(text):
   sections = {}

   all_functions = extract_functions(text, "Class")

   for func in all_functions:
      if func["name"] == "Omega_nu":
          sections["bg"] = write_func(func["name"], func["doc"])

   return sections
