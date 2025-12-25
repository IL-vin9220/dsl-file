# transformer.py
from lark import Transformer, Tree
from myast import ASTNode


class NoteTransformer(Transformer):
    # ---------------- block list ----------------
    def start(self, items):
        if isinstance(items, Tree):
            return list(items.children)
        elif isinstance(items, list):
            return items
        else:
            # nếu là token đơn lẻ, cũng bọc thành list
            return [items]

    # ---------------- Text & Heading ----------------
    def text_block(self, items):
        alignment = None
        content = []
        for i in items:
            if isinstance(i, str) and i.startswith("<align="):
                alignment = i
            else:
                content.append(str(i))
        return ASTNode("text", "".join(content), body={"alignment": alignment})

    def heading(self, items):
        return ASTNode("heading", "".join(str(i) for i in items))

    # ---------------- Table ----------------
    def table_block(self, items):
        rows = [[str(c) for c in r.children] for r in items]
        return ASTNode("table", rows, body={"rows": len(rows), "cols": len(rows[0]) if rows else 0})

    # ---------------- Calc ----------------
    def calc_block(self, items):
        expr = "".join(str(i) for i in items)
        return ASTNode("calc", expr)

    # ---------------- Code ----------------
    def code_block(self, items):
        lang = str(items[0])
        code = "".join(str(i) for i in items[1:])
        return ASTNode("code", {"language": lang, "code": code})

    # ---------------- PlantUML ----------------
    def plantuml_block(self, items):
        content = "".join(str(i) for i in items)
        return ASTNode("plantuml", content)

    # ---------------- AsciiDoc ----------------
    def asciidoc_block(self, items):
        content = "".join(str(i) for i in items)
        return ASTNode("asciidoc", content)

    # ---------------- Chart ----------------
    def chart_block(self, items):
        chart_type = str(items[0])
        data = "".join(str(i) for i in items[1:])
        return ASTNode("chart", {"type": chart_type, "data": data})

    # ---------------- Link ----------------
    def link_block(self, items):
        print("items in link_block:", items.pretty() if isinstance(items, Tree) else items)
        print("item 0: ", items[0])
        link_type = str(items[0])
        url = str(items[1])
        preview = str(items[2]) if len(items) > 2 else None
        return ASTNode("link", {"type": link_type, "url": url, "preview": preview})

    # ---------------- Image ----------------
    def image_block(self, items):
        src = str(items[0])
        options = {}  # parse options string nếu có
        if len(items) > 1:
            for opt in str(items[1]).split(","):
                key, val = opt.split("=")
                options[key.strip()] = val.strip()
        return ASTNode("image", src, body=options)

    # ---------------- Video ----------------
    def video_block(self, items):
        src = str(items[0])
        options = {}
        if len(items) > 1:
            for opt in str(items[1]).split(","):
                if "=" in opt:
                    key, val = opt.split("=")
                    options[key.strip()] = val.strip()
                else:
                    options[opt.strip()] = True
        return ASTNode("video", src, body=options)

    # ---------------- Blank ----------------
    def blank_line(self, items):
        return ASTNode("blank", None)

    # ---------------- Inline formatting ----------------
    def bold(self, items):
        return f"<b>{''.join(str(i) for i in items)}</b>"

    def italic(self, items):
        return f"<i>{''.join(str(i) for i in items)}</i>"

    def highlight(self, items):
        return f"<mark>{''.join(str(i) for i in items)}</mark>"

    def inline_code(self, items):
        return f"<code>{''.join(str(i) for i in items)}</code>"
    
