import os
from lark import Lark, Tree

# lấy folder hiện tại của parser.py
BASE_DIR = os.path.dirname(__file__)

# path tới main grammar
GRAMMAR_PATH = os.path.join(BASE_DIR, "grammar.lark")

# path tới folder chứa các subgrammars
IMPORT_PATH = os.path.join(BASE_DIR, "grammar")

TEXT_GRAMMAR = os.path.join(BASE_DIR, "grammar", "text.lark")
CALC_GRAMMAR = os.path.join(BASE_DIR, "grammar", "calc.lark")
TABLE_GRAMMAR = os.path.join(BASE_DIR, "grammar", "table.lark")
VIDEO_GRAMMAR = os.path.join(BASE_DIR, "grammar", "video.lark")
IMAGE_GRAMMAR = os.path.join(BASE_DIR, "grammar", "image.lark")
LINK_GRAMMAR = os.path.join(BASE_DIR, "grammar", "link.lark")
PLANTUML_GRAMMAR = os.path.join(BASE_DIR, "grammar", "plantuml.lark")
ASCIIDOC_GRAMMAR = os.path.join(BASE_DIR, "grammar", "asciidoc.lark")
HEADING_GRAMMAR = os.path.join(BASE_DIR, "grammar", "heading.lark")
CODE_GRAMMAR = os.path.join(BASE_DIR, "grammar", "code.lark")
CHART_GRAMMAR = os.path.join(BASE_DIR, "grammar", "chart.lark")

# LALR parsers
calc_parser  = Lark.open(CALC_GRAMMAR, parser="lalr")
table_parser = Lark.open(TABLE_GRAMMAR, parser="lalr")
code_parser  = Lark.open(CODE_GRAMMAR, parser="lalr")
# chart_parser = Lark.open(CHART_GRAMMAR, parser="lalr")

# Earley parsers
text_parser     = Lark.open(TEXT_GRAMMAR, parser="earley")
video_parser    = Lark.open(VIDEO_GRAMMAR, parser="earley")
image_parser    = Lark.open(IMAGE_GRAMMAR, parser="earley")
link_parser     = Lark.open(LINK_GRAMMAR, parser="earley")
plantuml_parser = Lark.open(PLANTUML_GRAMMAR, parser="earley")
asciidoc_parser = Lark.open(ASCIIDOC_GRAMMAR, parser="earley")
heading_parser  = Lark.open(HEADING_GRAMMAR, parser="earley")
chart_parser    = Lark.open(CHART_GRAMMAR, parser="lalr")

PARSERS = {
    "text": text_parser,
    "link": link_parser,
    "calc": calc_parser,
    "table": table_parser,
    "video": video_parser,
    "image": image_parser,
    "plantuml": plantuml_parser,
    "asciidoc": asciidoc_parser,
    "heading": heading_parser,
    "code": code_parser,
    "chart": chart_parser,
}


def parser(note_text: str):
    result = []

    lines = [line for line in note_text.strip().splitlines() if line.strip()]
    for line in lines:
        # simple detect block type theo prefix
        block_type = line.split()[0].lower()
        parser_for_block = PARSERS.get(block_type)
        if parser_for_block:
            tree = parser_for_block.parse(line+"\n")
            result.append(tree)
        else:
            # fallback: coi là text block
            tree = text_parser.parse(line+"\n")
            result.append(tree)

    # trả về Tree wrapper
    return Tree("start", result)