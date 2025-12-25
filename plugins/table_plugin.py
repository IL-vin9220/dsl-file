class TablePlugin:
    @staticmethod
    def supports(node):
        return node.type == "table"

    @staticmethod
    def execute(node):
        result = "[Table]\n"
        for row in node.content:
            result += " | ".join(row) + "\n"
        return result
