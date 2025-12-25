class AsciiDocPlugin:
    @staticmethod
    def supports(node):
        return node.type == "asciidoc"

    @staticmethod
    def execute(node):
        return f"[AsciiDoc]\n{node.content}"
