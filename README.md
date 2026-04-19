# QR Code Generator

A simple Python CLI project that generates a QR code image from any text or URL you provide.

## Overview

This project uses the `qrcode` Python package to:

- prompt for an input value (commonly a URL)
- prompt for an output file name
- generate a QR code image
- save it as a `.png` file

It is a beginner-friendly project for learning user input, file handling, and third-party package usage in Python.

## Features

- Fast QR code generation from terminal input
- Automatic `.png` extension if you do not provide one
- Works with any text content, not only links

## Project Structure

```text
.
|-- main.py
`-- README.md
```

## Requirements

- Python 3.8+
- pip

## Installation

1. Clone or download this project.
2. Open a terminal in the project folder.
3. Install dependencies:

```bash
pip install qrcode
```

## Usage

Run the script:

```bash
python main.py
```

You will be prompted for:

1. The value to encode (for example, a website URL)
2. The file name for the generated image

Example:

```text
Enter you url : https://example.com
Enter filename you want to save it as : my_qr
```

Output:

- A file named `my_qr.png` will be created in the current directory.

## Security and Privacy Note

- Do not put private credentials, API keys, tokens, passwords, or other secrets into QR codes.
- Do not commit generated QR images that contain sensitive information to version control.
- Prefer using temporary or non-sensitive demo values while learning.

## Troubleshooting

- If `ModuleNotFoundError: No module named 'qrcode'` appears, install the dependency again:

```bash
pip install qrcode
```

- If `python` is not recognized, install Python and ensure it is added to your PATH.

## License

This project is for learning and personal use.
