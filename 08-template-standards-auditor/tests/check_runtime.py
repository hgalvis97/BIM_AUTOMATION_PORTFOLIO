"""Development only. Python 3.12, CPython v2.7.18 Grammar/Grammar supplied as argv[1]."""
import ast
import sys
from pathlib import Path
from lib2to3.pgen2 import driver, pgen
from lib2to3.pytree import convert

grammar = pgen.generate_grammar(sys.argv[1])
grammar.keywords.pop('print', None)
parser = driver.Driver(grammar, convert)
files = sorted(Path('src').rglob('*.py'))
for path in files:
    source = path.read_text('ascii')
    parser.parse_string(source)
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Attribute):
            assert node.attr not in ('Transaction', 'Save', 'SaveAs', 'Close', 'Set',
                                     'OpenDocumentFile', 'Delete', 'Regenerate'), path
        if isinstance(node, ast.ImportFrom):
            assert node.module in ('__future__', 'pyrevit', 'operator') or node.module.startswith('p08_')
        if isinstance(node, ast.Import):
            assert all(i.name in ('os', 're', 'json', 'hashlib', 'uuid') for i in node.names)
print('Python 2.7 grammar and import/write API checks passed:', len(files))
