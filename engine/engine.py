# from dsl.parser import parser
# from transformers.transformer import NoteTransformer

class Engine:
    def __init__(self, plugins):
        self.plugins = plugins

    def execute(self, ast):
        results = []
        for node in ast:
            result = self.execute_node(node)
            results.append(result)
        return results

    def execute_node(self, node):
        for plugin in self.plugins:
            if plugin.supports(node):
                return plugin.execute(node)
        raise Exception(f"No plugin for node type: {node.type}")

