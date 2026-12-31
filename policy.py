"""Pure read-only mock policy service."""
import re
def list_rules():
    return [{"name":"demo-web","action":"allow"},{"name":"demo-block","action":"deny"}]
def get_rule(name: str):
    if not isinstance(name,str) or not re.fullmatch(r"[a-zA-Z0-9_-]{1,40}",name): raise ValueError("invalid rule name")
    return next((r for r in list_rules() if r["name"]==name),None)
def list_tools():
    return ["list_rules","get_rule"]
