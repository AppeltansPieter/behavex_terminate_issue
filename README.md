# Steps to reproduce issue

1. Compile `term.cpp` (e.g., for linux `g++ -fPIC -shared -O2 -o libfun.so term.cpp`)
2. Run behavex `LD_LIBRARY_PATH=. behavex --tags="@core" --parallel-processes 10 --parallel-scheme feature features/`
3. No test is run, but `behavex` exits with a zero error code
