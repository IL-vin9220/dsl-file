class CalcPlugin:
    @staticmethod
    def supports(node):
        return node.type == "calc"

    @staticmethod
    def execute(node):
        try:
            result = eval(node.content, {"__builtins__": None}, {})
            return f"[Calc] {node.content} = {result}"
        except Exception as e:
            return f"[Calc Error] {e}"
