class ChartPlugin:
    @staticmethod
    def supports(node):
        return node.type == "chart"

    @staticmethod
    def execute(node):
        chart_type = node.meta.get("type", "unknown") if hasattr(node, "meta") else "unknown"
        return f"[Chart {chart_type}]\n{node.content}"
