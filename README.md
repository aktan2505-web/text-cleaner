# Text Cleaner

A small, dependency-free Python command-line tool that removes unnecessary whitespace from plain-text input.

## Features

- Replaces repeated spaces and tabs with a single space.
- Removes leading and trailing whitespace from each line.
- Reduces consecutive blank lines to one.
- Normalizes Windows, macOS, and Unix line endings.
- Reads from a UTF-8 text file or standard input.
- Writes to the terminal or an output file.
- Uses only the Python standard library.

## Requirements

- Python 3.8 or newer

No third-party packages are required.

## Usage

### Clean a file and print the result

```bash
python cleaner.py input.txt
```

### Save the cleaned text to another file

```bash
python cleaner.py input.txt --output cleaned.txt
```

### Read text from standard input

```bash
cat input.txt | python cleaner.py
```

You can also run the script without an input filename and paste text into the terminal. Press `Ctrl+D` (macOS/Linux) or `Ctrl+Z`, then `Enter` (Windows) to finish input.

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

## Error handling

If an input or output file cannot be accessed, the program prints an error message to standard error and exits with a non-zero status.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
