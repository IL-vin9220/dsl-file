from dsl.parser import parser
from transformers.transformer import NoteTransformer
from engine.engine import Engine
from plugins.text_plugin import TextPlugin
from plugins.table_plugin import TablePlugin
from plugins.calc_plugin import CalcPlugin
from plugins.code_plugin import CodePlugin
from plugins.plantuml_plugin import PlantUMLPlugin
from plugins.asciidoc_plugin import AsciiDocPlugin
from plugins.chart_plugin import ChartPlugin
from plugins.link_plugin import LinkPlugin
from plugins.image_plugin import ImagePlugin
from plugins.video_plugin import VideoPlugin
from plugins.heading_plugin import HeadingPlugin

note_text = """
text Hello
link( web: https://example.com)
"""

# chuyển hết về lowercase để dễ so khớp
note_text = note_text.lower()

tree = parser(note_text)
print("tree start\n")
print(tree.pretty())
print("\ntree end\n")
ast = NoteTransformer().transform(tree)

print(ast)

engine = Engine([
    TextPlugin(),
    LinkPlugin(),
    ImagePlugin(),
    VideoPlugin(),
    HeadingPlugin(),
    TablePlugin(),
    CalcPlugin(),
    CodePlugin(),
    PlantUMLPlugin(),
    AsciiDocPlugin(),
    ChartPlugin()
])

result = engine.execute(ast)
print(result)

