# ast.py
from dataclasses import dataclass

@dataclass
class ASTNode:
    type: str
    props: dict
    body: any = None
