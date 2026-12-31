# Text Cleaner

[![Python checks](https://github.com/aktan2505-web/text-cleaner/actions/workflows/python.yml/badge.svg)](https://github.com/aktan2505-web/text-cleaner/actions/workflows/python.yml)

A small, dependency-free Python tool for removing unnecessary whitespace from plain text. Use it from the command line or through a simple desktop interface.

## Features

- Replaces repeated spaces and tabs with a single space.
- Removes leading and trailing whitespace from each line.
- Reduces consecutive blank lines to one.
- Normalizes Windows, macOS, and Unix line endings.
- Includes a desktop interface with **Clean text**, **Copy**, and **Clear** actions.
- Shows a live character count in the desktop interface.
- Uses only the Python standard library.

## Requirements

- Python 3.8 or newer
- Tkinter (usually included with standard Python installations)

No third-party packages are required.

## Installation

### Install from GitHub

Make sure Python 3.8 or newer and Git are installed. Then run:

```bash
git clone https://github.com/aktan2505-web/text-cleaner.git
cd text-cleaner
python -m pip install .
```

You can also install the published `v0.1.0` release directly with pip:

```bash
python -m pip install "git+https://github.com/aktan2505-web/text-cleaner.git@v0.1.0"
```

The direct GitHub installation requires Git to be available on your system.

After installation, clean text from the command line:

```bash
text-cleaner input.txt
text-cleaner input.txt --output cleaned.txt
cat input.txt | text-cleaner
```

To launch the desktop interface:

```bash
text-cleaner-gui
```

The desktop command requires Tkinter, which is included with many Python installations. If your system does not include Tkinter, install the matching system package for your Python version.

To build distribution files locally:

```bash
python -m pip install build
python -m build
```

This creates a source archive and a wheel in the `dist/` directory.

## Desktop app

Run:

```bash
python app.py
```

Paste or type text into the large text area, then choose **Clean text**. Use **Copy** to copy the result or **Clear** to empty the editor.

## Command-line usage

Clean a file and print the result:

```bash
python cleaner.py input.txt
```

Save the cleaned text to another file:

```bash
python cleaner.py input.txt --output cleaned.txt
```

Read from standard input:

```bash
cat input.txt | python cleaner.py
```

You can also run `python cleaner.py` and paste text into the terminal. Press `Ctrl+D` (macOS/Linux) or `Ctrl+Z`, then `Enter` (Windows) to finish input.

## Example

Input:

```text
This    is   a   line.


This		is another line.
```

Output:

```text
This is a line.

This is another line.
```

Text Cleaner only normalizes whitespace. It does not change wording, spelling, punctuation, or grammar.

## Tests

Run the automated unit tests with:

```bash
python -m unittest discover -s tests -v
```

The test suite covers text-cleaning behavior and command-line input/output. GitHub Actions runs the tests and checks Python syntax on Python 3.8, 3.10, and 3.12 for pushes and pull requests to the `main` branch.

## Contributing

Bug reports, ideas, and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a change.

## Error handling

If an input or output file cannot be accessed, the command-line tool prints an error message to standard error and exits with a non-zero status.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
