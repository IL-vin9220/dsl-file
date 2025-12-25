class VideoPlugin:
    @staticmethod
    def supports(node):
        return node.type == "video"

    @staticmethod
    def execute(node):
        options = node.meta if hasattr(node, "meta") else {}
        return f"[Video] {node.content} Options: {options}"
