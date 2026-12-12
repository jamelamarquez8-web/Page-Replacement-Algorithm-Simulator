# Page Replacement Algorithm Simulator

**PT 101 – Platform Technologies | Batangas State University**

A Python program that simulates three operating-system page replacement algorithms:

- **FIFO (First In, First Out):** replaces the page that entered memory first.
- **LRU (Least Recently Used):** replaces the page that has not been used for the longest time.
- **Optimal:** replaces the page whose next use is farthest in the future, or that will not be used again.

## Requirements
- Python 3
- No external libraries required

## How to run
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python page_replacement.py
```

4. Enter a page-reference string, separated by spaces or commas.
5. Enter a positive number of page frames.

## Browser demo
Open the GitHub Pages site (after enabling Pages in repository Settings) to run an interactive browser-based simulation. The browser demo runs FIFO, LRU, and Optimal using the same input format.

## Sample input
```text
7 0 1 2 0 3 0 4 2 3 0 3 2
3
```

## Project files
- `index.html` – interactive browser-based simulator for GitHub Pages
- `page_replacement.py` – complete Python source code
- `USER_GUIDE.md` – instructions and output explanation
- `TEST_CASES.md` – sample test cases and expected results
- `CONTRIBUTIONS_TEMPLATE.md` – group contribution record template

## Academic integrity
This project should be reviewed, tested, and understood by all group members. Update the contribution record with actual work completed by each member. Cite any external references and disclose assistance/tools according to course policy.
