class PlantUMLPlugin:
    @staticmethod
    def supports(node):
        return node.type == "plantuml"

    @staticmethod
    def execute(node):
        return f"[PlantUML]\n{node.content}"
