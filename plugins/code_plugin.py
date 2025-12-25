class CodePlugin:
    @staticmethod
    def supports(node):
        return node.type == "code"

    @staticmethod
    def execute(node):
        lang = node.meta.get("language", "text") if hasattr(node, "meta") else "text"
        return f"[{lang} code]\n{node.content}"
