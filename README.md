# Xlyon Programming Language

**Xlyon** is a modern, Python-inspired language for machine learning, data science, and more.  
It features strict typing, async/await, native ML pipeline syntax, and a flexible package manager (**xip**) for both Xlyon and Python libraries.

## Features
- Python-like syntax, indentation-based
- Strict type enforcement (optional)
- First-class async/await
- ML pipeline syntax (`|>`)
- Auto-import standard libraries
- Interoperability with Python libraries

## Getting Started

### Run Xlyon Code
```sh
python xlyon/interpreter.py examples/hello.xly
```

### Interactive Terminal
```sh
python xlyon/terminal.py
```

### Compile Xlyon to Python
```sh
python xlyon/compiler.py examples/hello.xly
```

### Package Manager (xip)
Install Python/Xlyon libs:
```sh
python xip/xip.py install numpy
python xip/xip.py install xlyon_math
```
Publish your own libs:
```sh
python xip/xip.py publish libs/xlyon_math.py
```

## Python Libraries in xlibs

### Creating Python Libraries

You can create Python libraries in the `xlibs` folder using `setuptools`.  
Example structure:
```
xlibs/
  yourlib/
    setup.py
    yourlib/
      __init__.py
```
To install from `xlibs`, run:
```sh
python xip/xip.py install yourlib
```

### Publishing Libraries

To publish your Python library, use the following from the library's directory:
```sh
python setup.py sdist bdist_wheel
twine upload dist/*
```

## Example: ML Workflow
```xlyon
import numpy as np
async def train(X, y):
    model = xlyon_ml.LinearRegression()
    await model.fit(X, y)
    return model
```

## Library Development

Create Xlyon libraries in `libs/`  
Create Python libraries in `xlibs/`  
Publish to registry (coming soon) with `xip publish`.

## Roadmap

- Xlyon registry for libraries
- Full compiler to Python bytecode
- Async/await support in runtime
- Advanced ML pipeline syntax
