class TextPlugin:
    @staticmethod
    def supports(node):
        return node.type == "text"

    @staticmethod
    def execute(node):
        alignment = "left"
        if hasattr(node, "body"):
            alignment = node.body.get("alignment", "left")
        return f"[Text - align={alignment}] {node.content}"
