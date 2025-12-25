class HeadingPlugin:
    @staticmethod
    def supports(node):
        return node.type == "heading"

    @staticmethod
    def execute(node):
        return f"\n=== {node.content.upper()} ==="
