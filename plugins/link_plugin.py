class LinkPlugin:
    @staticmethod
    def supports(node):
        return node.type == "link"

    @staticmethod
    def execute(node):
        url_type = node.meta.get("type", "web") if hasattr(node, "meta") else "web"
        preview = node.meta.get("preview") if hasattr(node, "meta") else None
        result = f"[Link {url_type}] {node.content}"
        if preview:
            result += f" Preview: {preview}"
        return result
