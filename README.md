# Regex Case-Insensitive Search

A simple Python example demonstrating case-insensitive regular expression matching with `re.findall()` using both `re.IGNORECASE` and its shorthand alias `re.I`.

## Features

- Searches a string case-insensitively with Python's built-in `re` module (no external packages required).
- Shows that `re.IGNORECASE` and `re.I` produce the exact same result.

## Project Structure

```text
regex_case_insensitive_search/
├── regex_search.py   # Case-insensitive re.findall() example
├── .gitignore        # Git ignore rules
└── README.md         # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/regex_case_insensitive_search.git
   cd regex_case_insensitive_search
   ```

2. Run the script:
   ```bash
   python regex_search.py
   ```

### Expected Output

```text
['Surat']
['Surat']
```

## Fixes Applied

- Fixed pattern typo `"suart"` → `"surat"` on the second `re.findall()` call (previously returned `[]`).
- Updated the comment typo `"spain in thr text"` → `"surat in the text"`.
