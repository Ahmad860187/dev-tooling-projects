# profiling

A small script with three functions (one that sleeps, one quick loop, one loop over ten million numbers), profiled three ways, then profiled again after replacing the quick loop with `sum()` over a generator.

- `before/` has the original `fast_function`.
- `after/` replaces it with `optimized_fast_function`. Everything else is the same.

Each folder has the plain script, a line-profiler version, a memory-profiler version and a unittest suite that checks timing and memory.

## Run it

```bash
pip install line_profiler memory_profiler coverage
cd before            # or: cd after
python -m cProfile -s time profiler.py
python profiler_lineprofiler.py
python -m memory_profiler profiler_memoryprofiler.py
coverage run -m unittest discover
coverage report -m
coverage html        # opens from htmlcov/index.html
```

What the profiles show: almost all the time goes to the 2-second `sleep` and the ten-million-step loop, so the `sum()` change barely moves the total. Profiling first is what tells you that.
