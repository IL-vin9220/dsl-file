class ImagePlugin:
    @staticmethod
    def supports(node):
        return node.type == "image"

    @staticmethod
    def execute(node):
        options = node.meta if hasattr(node, "meta") else {}
        return f"[Image] {node.content} Options: {options}"
