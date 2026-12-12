# User Guide

## 1. Project description
The Page Replacement Algorithm Simulator demonstrates how an operating system chooses a page to remove when a page fault occurs and all memory frames are occupied.

## 2. System requirements
- Python 3 installed
- Windows, macOS, or Linux
- No third-party Python packages

## 3. Running the Python program
1. Save `page_replacement.py`.
2. Open Command Prompt, Terminal, or the VS Code terminal.
3. Change directory to the folder containing the file.
4. Execute `python page_replacement.py` (on some systems, use `python3 page_replacement.py`).
5. Enter the page-reference string, such as `7 0 1 2 0 3 0 4 2 3 0 3 2`.
6. Enter the number of frames, such as `3`.

## 4. Using the browser simulator
1. Open the project's GitHub Pages website.
2. Enter page references separated by spaces or commas.
3. Enter a positive number of frames.
4. Select **Run simulation**.
5. Compare the frame-by-frame results, hits, faults, and percentages for FIFO, LRU, and Optimal.

## 5. Understanding the output
- **Page:** the requested page number.
- **Frame Contents:** pages currently stored in memory after processing the reference.
- **HIT:** the requested page was already in a frame.
- **FAULT:** the requested page was not in a frame and had to be loaded.
- **Final Frames:** the frame contents after all references are processed.
- **Hit Percentage:** (hits / total references) × 100.
- **Fault Percentage:** (faults / total references) × 100.

## 6. Algorithm descriptions
- **FIFO:** replaces the page that has been in memory the longest.
- **LRU:** replaces the page whose most recent use was farthest in the past.
- **Optimal:** replaces the page whose next use is farthest in the future; if it is never used again, it is selected first.

## 7. Input validation
The Python program rejects an empty page-reference string, non-numeric input, negative page numbers, and a frame count that is zero or negative. The browser simulator also validates the reference string and frame count before running.
