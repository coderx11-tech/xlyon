# Stub for future compiler features: Xlyon -> Python bytecode
def compile_xlyon_to_python(xlyon_code: str) -> str:
    # For now, just return the same code
    return xlyon_code

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python compiler.py <xlyon_file>")
    else:
        with open(sys.argv[1], 'r') as f:
            code = f.read()
            py_code = compile_xlyon_to_python(code)
            with open(sys.argv[1] + ".py", 'w') as out:
                out.write(py_code)
            print(f"Compiled to {sys.argv[1]}.py")
