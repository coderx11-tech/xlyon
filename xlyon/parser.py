import re

class XlyonParser:
    def parse(self, code: str):
        # Very simple parser for demo; would use AST in real
        lines = code.strip().splitlines()
        tree = []
        for line in lines:
            line = line.strip()
            if line.startswith('def '):
                m = re.match(r'def (\w+)\((.*?)\)( -> (\w+))?:', line)
                if m:
                    tree.append({'type': 'func_def', 'name': m.group(1), 'params': m.group(2), 'return_type': m.group(4)})
            elif '=' in line:
                name, val = line.split('=', 1)
                tree.append({'type': 'assign', 'name': name.strip(), 'value': val.strip()})
            elif line.startswith('print('):
                tree.append({'type': 'print', 'expr': line[6:-1]})
            else:
                tree.append({'type': 'expr', 'expr': line})
        return tree
