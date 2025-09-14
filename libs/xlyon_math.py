# Example Xlyon-native library: xlyon_math
def add(a: int, b: int) -> int:
    return a + b

def mul(a: int, b: int) -> int:
    return a * b

def pipeline(*funcs):
    def run_pipe(x):
        for f in funcs:
            x = f(x)
        return x
    return run_pipe
