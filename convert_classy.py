import ast
import textwrap
from collections import defaultdict
import re

SECTION_UNDERLINE_RE = re.compile(r"^-+$")

# All known class modules (perhaps might need updating in future versions !)
module_list = ["ba", "th", "pt", "pm", "fo", "tr", "hr", "le", "sd", "op", "pr"]

# If this function is called, then despite not using any self.xy, it still depends on the following xy
SPECIAL_CALLS = {"get_pk_arrays":"fo", "get_pk_all":"fo","get_transfer_and_k_and_z":"tr"}

# Convert a function into a list of dependencies (which self.xy it refers to)
# The xy here are only allowed to come from 'known_modules'
def _find_self_dependencies(
    node: ast.FunctionDef | ast.AsyncFunctionDef,
    known_modules: set[str],
    special_calls: dict[str, str] | None = None,
) -> list[str]:
    """Return sorted unique module names referenced via `self.<mod>` or `self.<fn>(...)`."""
    special_map = special_calls or {}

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
            elif (
                isinstance(sub, ast.Call)
                and isinstance(sub.func, ast.Attribute)
                and isinstance(sub.func.value, ast.Name)
                and sub.func.value.id == "self"
                and (dep := special_map.get(sub.func.attr)) is not None
            ):
                found.add(dep)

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
            dependencies = _find_self_dependencies(node, module_list, special_calls=SPECIAL_CALLS)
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



# To convert a doc into something human-readable
def sanitize_doclines(doc):
    doclines = doc.strip().splitlines()

    # First, delete double "Return" statements
    if doclines and doclines[0].strip().startswith("Return"):
      next_idx = next(
          (i for i, line in enumerate(doclines[1:], start=1) if line.strip()),
          None,
      )
      if next_idx is not None and doclines[next_idx].strip().startswith("Return"):
          doclines = doclines[next_idx:]

    # Second, determine the actual Parameters/Returns
    start_par, end_par = find_section(doclines,"Parameters")
    if start_par:
      replacement = format_parameters(parse_entries(doclines[start_par+2:end_par]))
      doclines[start_par:end_par] = replacement
    start_ret, end_ret = find_section(doclines,"Returns")
    if start_ret:
      replacement = format_returns(parse_entries(doclines[start_ret+2:end_ret]))
      doclines[start_ret:end_ret] = replacement
    return doclines

def find_section(doclines: list[str], title: str) -> tuple[int, int] | None:
    """Return (start_idx, end_idx) for `title` + underline through its body."""
    for i in range(len(doclines) - 1):
        header = doclines[i].strip()
        underline = doclines[i + 1].strip()
        if header == title and len(underline) >= 3 and SECTION_UNDERLINE_RE.match(underline):
            start = i
            end = len(doclines)
            for j in range(i + 2, len(doclines) - 1):
                next_hdr = doclines[j].strip()
                next_ul = doclines[j + 1].strip()
                if next_hdr and len(next_ul) >= 3 and SECTION_UNDERLINE_RE.match(next_ul):
                    end = j
                    break
            return start, end
    return None, None
def parse_entries(section_lines: list[str]) -> list[tuple[str, list[str]]]:
    """Parse entries like `x : int` + indented description lines."""
    entries: list[tuple[str, list[str]]] = []
    current_sig: str | None = None
    current_desc: list[str] = []

    for line in section_lines:
        stripped = line.strip()
        if not stripped:
            if current_sig is not None:
                current_desc.append("")
            continue

        # Top-level entry (not indented) vs. description line (indented)
        indent = len(line) - len(line.lstrip(" "))
        if indent == 0:
            if current_sig is not None:
                entries.append((current_sig, current_desc))
            current_sig = stripped
            current_desc = []
        else:
            current_desc.append(stripped)

    if current_sig is not None:
        entries.append((current_sig, current_desc))

    return entries
# How do we want parameters/return types to look like?
def format_parameters(entries: list[tuple[str, list[str]]]) -> list[str]:
    out: list[str] = []
    for sig, desc in entries:
        name = sig.split(":", 1)[0].strip()
        if name.startswith("None"):
            continue
        summary = " ".join(d for d in desc if d)
        out.append(f":param {name}: {summary}" if summary else f"  :param {name}:")
    return out


def format_returns(entries: list[tuple[str, list[str]]]) -> list[str]:
    if not entries:
        return []

    names: list[str] = []
    summaries: list[str] = []
    for sig, desc in entries:
        name = sig.split(":", 1)[0].strip()
        if name == "None" or sig.strip().endswith(": None"):
            continue
        names.append(name)
        summaries.append(" ".join(d for d in desc if d))
    if len(names)==1:
      return []

    out: list[str] = []
    out.append(f":returns: Tuple ``({', '.join(names)})`` containing")
    out.append("")
    if any(summaries):
      for name, summary in zip(names, summaries):
        out.append(f"   - **{name}**: {summary}" if summary else f"  :return {name}:")

    return out

# Convert a name and docstring to valid markdown
def write_func(name, args, doc, is_prop):
    header = f"{name}({' , '.join(args)})" if args else name
    doclines = sanitize_doclines(doc)
    indented_doc = "\n".join(
        f"   {line}" if line.strip() else ""
        for line in doclines
    )
    pre_header = ".. py:property::" if is_prop else ".. py:function::"
    return f"{pre_header} {header}\n\n{indented_doc}\n"

DEFAULT_CHARS: tuple[str, ...] = ("=", "-", "~", "^", "+", "*")
def sphinx_section(
    title: str,
    priority: int = 1,
    *,
    chars: tuple[str, ...] = DEFAULT_CHARS,
    overline_top: bool = False,
) -> str:
    """Render a title string as a reStructuredText / Sphinx section."""
    cleaned = " ".join(title.splitlines()).strip()
    if not cleaned:
        raise ValueError("Title must not be empty.")
    if priority < 1:
        raise ValueError("Priority must be >= 1.")
    if priority > len(chars):
        raise ValueError(f"Priority {priority} exceeds available chars ({len(chars)}).")

    char = chars[priority - 1]
    if len(char) != 1:
        raise ValueError("Each section marker must be a single character.")

    underline = char * len(cleaned)
    if overline_top and priority == 1:
        return f"{underline}\n{cleaned}\n{underline}"
    return f"{cleaned}\n{underline}"





def group_into_subsections(
    items: list[dict],
    section_specs: list[tuple[str, list[str]]],
    default_title: str = "Other",
) -> dict[str, list[dict]]:
    name_to_section: dict[str, str] = {}
    section_order: list[str] = []
    section_names: dict[str, list[str]] = {}

    for title, names in section_specs:
        if title not in section_names:
            section_order.append(title)
            section_names[title] = []
        for name in names:
            if name not in name_to_section:
                name_to_section[name] = title
                section_names[title].append(name)

    buckets: defaultdict[str, dict[str, list[dict]]] = {
        title: defaultdict(list) for title in section_order
    }
    default_items: list[dict] = []

    for item in items:
        name = item["name"]
        target = name_to_section.get(name)
        if target is not None:
            buckets[target][name].append(item)
        else:
            default_items.append(item)

    result: dict[str, list[dict]] = {}
    for title in section_order:
        ordered_items: list[dict] = []
        for name in section_names[title]:
            ordered_items.extend(buckets[title].get(name, ()))
        result[title] = ordered_items

    if default_title in result:
        result[default_title].extend(default_items)
    else:
        result[default_title] = default_items

    return result

def convert_classy_sections(text):
    sections = ["bg", "par", "th", "spec", "tr", "other"]

    all_functions = extract_functions(text, "Class")

    # First, sub-sort the possible functions into the different sections
    sec_functions = {x:[] for x in sections}

    add_to_spectra = ["scale_independent_growth_factor_f", "scale_independent_growth_factor_f_sigma8", "scale_independent_growth_factor", "scale_independent_f_sigma8", "effective_f_sigma8", "nonlinear_scale","nonlinear_scale_cb"]
    excludes = ["__init__", "get_current_derived_parameters","get_derived_parameter", "__call__", "set_baseline"]
    for func in all_functions:
       if func["name"] in excludes:
           continue
       if func["prop"]:
           sec_functions["par"].append(func)
       elif ("hr" in func["deps"] or "le" in func["deps"] or "fo" in func["deps"]) or func["name"] in add_to_spectra:
           sec_functions["spec"].append(func)
       elif ("tr" in func["deps"] or "pt" in func["deps"] or "pm" in func["deps"]):
           sec_functions["tr"].append(func)
       elif set(func["deps"]) == set(["ba"]):
           sec_functions["bg"].append(func)
       elif set(func["deps"]) == set(["ba","th"]) or set(func["deps"]) == set(["th"]):
           sec_functions["th"].append(func)
       else:
           sec_functions["other"].append(func)

    SECTION_PRIORITY = 4
    SECTION_OVERLINE_TOP = False
    section_subsectioning = {x:{} for x in sections}
    section_subsectioning["bg"] = {"highlight": ["get_background", "Hubble", "comoving_distance", "luminosity_distance", "angular_distance", "angular_distance_from_to"], "Density Utilities":["Om_m","Om_b","Om_cdm","Om_ncdm"],"deprecated":["Omega0_m","Omega0_k","Omega0_cdm"]}
    section_subsectioning["th"] = {"highlight": ["get_thermodynamics"]}
    section_subsectioning["spec"] = {"CMB":["ell_factor","lensed_cl","raw_cl"], "Density":["density_cl"] ,"Power spectrum":["get_pk_all", "get_pk_and_k_and_z", "pk_tilt"], "Primary":["S8","sigma8","sigma","sigma8_cb","sigma_cb"],"deprecated": ["pk","pk_lin", "pk_cb", "pk_lin_at_k_and_z", "pk_cb_lin", "pk_numerical_nw", "pk_analytic_nw", "get_pk", "get_pk_lin","get_pk_cb", "get_pk_cb_lin","nonlinear_scale", "nonlinear_scale_cb"]}
    section_subsectioning["tr"] = {"Spectra":["get_transfer_and_k_and_z","get_Weyl_pk_and_k_and_z"],"Getters":["get_perturbations", "get_primordial","get_sources","get_transfer"]}

    section_descriptions = {x:
      {"Other":sphinx_section("Other functions", priority=SECTION_PRIORITY, overline_top=SECTION_OVERLINE_TOP),
       "highlight":sphinx_section("Most useful functions", priority=SECTION_PRIORITY, overline_top=SECTION_OVERLINE_TOP),
       "deprecated":sphinx_section("Deprecated", priority=SECTION_PRIORITY, overline_top=SECTION_OVERLINE_TOP)+"\n"+".. warning::\n  These functions should never be used, they are deprecated an will be removed in future releases\n\n"}
       for x in sections}

    section_descriptions["par"]["Other"] = """
Convenience functions
^^^^^^^^^^^^^^^^^^^^^

These are convenience functions for you to get to your favorite quantities faster.

.. hint :: These properties return an object called ``CallableFloat``, which inherits from float but allows old syntax with ``quantity()`` to persist, i.e., ``cosmo.h`` and ``cosmo.h()`` both work. In case you have any trouble with this special object (which should not occur), please report this to the developers. In any case, you can just do ``float(quantity)`` to make it a normal floating point number.
"""

    for section in sections:
        if section in section_subsectioning:
            sec_functions[section] = group_into_subsections(sec_functions[section], section_subsectioning[section].items())
        if "deprecated" in sec_functions[section]:
            sec_functions[section]["deprecated"] = sec_functions[section].pop("deprecated")

    autoheader = """

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.

"""
    sections = {x:"" for x in sections}
    #print("DEBUG:", all_functions)
    for section in sections:
        sections[section] += autoheader
        #print(f"DEBUG ({section}):", sec_functions[section])
        for subsection in sec_functions[section]:
            contained_functions = sec_functions[section][subsection]
            if not any(contained_functions):
              continue
            #sections[section] += "SUBSECTION = "+subsection+"\n\n"
            if subsection in section_descriptions[section]:
              sections[section] += section_descriptions[section][subsection]+"\n\n"
            else:
              sections[section] += sphinx_section(subsection, priority=SECTION_PRIORITY, overline_top=SECTION_OVERLINE_TOP)+"\n\n"
            for func in contained_functions:
                sections[section] += "\n"+write_func(func["name"], func["args"], func["doc"], func["prop"])
        #quit()

    return sections
