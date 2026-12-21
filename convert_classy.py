import ast
import textwrap

# All known class modules (perhaps might need updating in future versions !)
module_list = ["ba", "th", "pt", "pm", "fo", "tr", "hr", "le", "sd", "op", "pr"]

# Convert a function into a list of dependencies (which self.xy it refers to)
# The xy here are only allowed to come from 'known_modules'
def _find_self_dependencies(
    node: ast.FunctionDef | ast.AsyncFunctionDef,
    known_modules: set[str],
) -> list[str]:
    """Return sorted unique `xy` names referenced as `self.xy` in `node`'s body."""
    body = node.body
    if (
        body
        and isinstance(body[0], ast.Expr)
        and isinstance(body[0].value, ast.Constant)
        and isinstance(body[0].value.value, str)
    ):
        body = body[1:]

    found: set[str] = set()
    for stmt in body:
        for sub in ast.walk(stmt):
            if (
                isinstance(sub, ast.Attribute)
                and sub.attr in known_modules
                and isinstance(sub.value, ast.Name)
                and sub.value.id == "self"
            ):
                found.add(sub.attr)

    return sorted(found)

# Extract arguments from function (except for self)
def _extract_args(node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[str]:
    """Return parameter names for a method (excluding `self`)."""
    args = node.args
    names: list[str] = []

    positional = [*args.posonlyargs, *args.args]
    if positional and positional[0].arg == "self":
        positional = positional[1:]

    names.extend(arg.arg for arg in positional)
    if args.vararg is not None:
        names.append(f"*{args.vararg.arg}")
    names.extend(arg.arg for arg in args.kwonlyargs)
    if args.kwarg is not None:
        names.append(f"**{args.kwarg.arg}")

    return names

# Check if a given function is a property or not
def _is_property(node: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    """Return True if `node` is decorated as a `@property` (or aliased/qualified property)."""
    for dec in node.decorator_list:
        if isinstance(dec, ast.Name) and dec.id == "property":
            return True
        if isinstance(dec, ast.Attribute) and dec.attr == "property":
            return True
    return False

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
            dependencies = _find_self_dependencies(node, module_list)
            arguments = _extract_args(node)
            is_property = _is_property(node)
            functions.append({
                "name":node.name,
                "args":arguments,
                "doc":docstring,
                "deps":dependencies,
                "prop":is_property,
            })

    return functions

# Convert a name and docstring to valid markdown
def write_func(name, args, doc, is_prop):
    header = f"{name}({' , '.join(args)})" if args else name
    indented_doc = "\n".join(
        f"   {line}" if line.strip() else ""
        for line in doc.strip().splitlines()
    )
    pre_header = ".. py:property::" if is_prop else "..  py:function::" 
    return f"{pre_header} {header}\n\n{indented_doc}\n"


def convert_classy_sections(text):
   sections = ["bg", "par", "th", "spec", "other"]

   all_functions = extract_functions(text, "Class")

   autoheader = """
==============================
Auto-generated documentation
==============================

.. note::

   The following part is automatically parsed from ``python/classy/classy.py``.
   We would appreciate if you report any bugs/incorrect parses to the developers.
   
"""
   sections = {x:autoheader for x in sections}
   print("DEBUG:", all_functions)
   add_to_spectra = ["scale_independent_growth_factor_f", "scale_independent_growth_factor_f_sigma8", "scale_independent_growth_factor"]
   excludes = ["__init__"]
   for func in all_functions:
       if func["prop"]:
           sections["par"] += "\n"+write_func(func["name"], func["args"], func["doc"], func["prop"])
       elif ("hr" in func["deps"] or "le" in func["deps"] or "fo" in func["deps"]) or func["name"] in add_to_spectra:
           sections["spec"] += "\n"+write_func(func["name"], func["args"], func["doc"], func["prop"])
       elif set(func["deps"]) == set(["ba"]):
           sections["bg"] += "\n"+write_func(func["name"], func["args"], func["doc"], func["prop"])
       elif set(func["deps"]) == set(["ba","th"]) or set(func["deps"]) == set(["th"]):
           sections["th"] += "\n"+write_func(func["name"], func["args"], func["doc"], func["prop"])
       elif not func["name"] in excludes:
           sections["other"] += "\n"+write_func(func["name"], func["args"], func["doc"], func["prop"])
   return sections
