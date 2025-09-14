class XlyonRuntime:
    def __init__(self):
        self.env = {}

    def execute(self, tree):
        result = None
        for node in tree:
            if node['type'] == 'assign':
                self.env[node['name']] = eval(node['value'], {}, self.env)
            elif node['type'] == 'print':
                val = eval(node['expr'], {}, self.env)
                print(val)
                result = val
            elif node['type'] == 'func_def':
                # Store as Python function for now
                self.env[node['name']] = lambda *args: None
            elif node['type'] == 'expr':
                result = eval(node['expr'], {}, self.env)
        return result
