# pybuilder-calculator

A small math module (`add`, `subtract`, `multiply`, `divide`, `modulus`, `power`, `square_root`) built, tested and packaged with PyBuilder. `divide` and `modulus` raise `ValueError` on a zero divisor, and `square_root` does the same on a negative number.

- `src/main/python/calculator/__init__.py`: the seven functions
- `tests/unittest/calculator/test_calculator.py`: 7 unit tests, one per function
- `build.py`: the PyBuilder project. It points the unittest plugin at `test_*` files, since PyBuilder looks for `*_tests.py` by default.

## Build

```bash
pip install pybuilder
pyb            # default task: publish (runs the tests, then builds the package in target/)
```

Tests on their own:

```bash
cd src/main/python
python -m unittest discover -s ../../../tests/unittest/calculator -p "test_*.py"
```
