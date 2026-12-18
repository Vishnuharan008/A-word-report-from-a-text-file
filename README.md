# EdBytes Milestone 3 – Word Report from a Text File

This Python project reads a UTF-8 text file, counts its lines and cleaned words, and reports the five most common words.

## Files

| File | Purpose |
|---|---|
| `word_report.py` | Main Python program |
| `notes.txt` | Sample fictional text file |
| `output_notes.txt` | Example output for `notes.txt` |
| `output_missing.txt` | Example output when a file is missing |
| `README.md` | Project instructions |

## Requirements covered

- Opens the file using `with open(filename, "r", encoding="utf-8")`.
- Counts lines and words.
- Converts each word to lowercase.
- Removes punctuation from both ends with `strip(string.punctuation)`.
- Uses `collections.Counter` to display the five most common words.
- Handles a missing file with a friendly message instead of a traceback.

## Run the program

```bash
python word_report.py
```

This reads `notes.txt` by default.

To use another file:

```bash
python word_report.py another_file.txt
```

## Expected output files

The example outputs are saved in `output_notes.txt` and `output_missing.txt`.

To generate the missing-file example yourself:

```bash
python word_report.py does_not_exist.txt
```

## Upload to GitHub

1. Extract this ZIP file.
2. Sign in at https://github.com/.
3. Create a new repository named `edbytes-word-report`.
4. Upload all files from this folder.
5. Click **Commit changes**.
6. Copy the repository URL.
7. Submit that URL in EdBytes under **Submit work**.

Note: The included `notes.txt` is a sample fictional text. If the EdBytes starter ZIP provides its own `notes.txt`, replace this sample with the supplied file before generating the final output.
