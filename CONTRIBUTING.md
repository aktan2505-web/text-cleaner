# Contributing

Thanks for your interest in improving Text Cleaner!

## How to contribute

1. Open an issue to describe a bug or propose a substantial change.
2. Fork the repository and create a branch for your work.
3. Make a focused change and add or update tests when appropriate.
4. Run the checks locally:
   ```bash
   python -m unittest discover -s tests -v
   python -m py_compile cleaner.py app.py
   ```
5. Open a pull request and explain what changed and why.

## Guidelines

- Keep the project dependency-free unless a dependency is clearly necessary.
- Follow the existing Python style and keep functions small and readable.
- Preserve compatibility with Python 3.8 or newer.
- Do not include unrelated formatting or generated files in a pull request.
- Describe any user-visible behavior changes in the pull request.

By contributing, you agree that your contributions may be distributed under the project's MIT License.
