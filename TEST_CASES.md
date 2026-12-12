# Test Cases

Use these cases to verify the program. The expected totals below are based on the algorithms implemented in `page_replacement.py`.

## Test Case 1 – Standard reference string
**Input**
- Page references: `7 0 1 2 0 3 0 4 2 3 0 3 2`
- Frames: `3`

**Expected totals**

| Algorithm | Hits | Faults |
|---|---:|---:|
| FIFO | 3 | 10 |
| LRU | 4 | 9 |
| Optimal | 6 | 7 |

## Test Case 2 – One frame
**Input**
- Page references: `1 2 1 3 1`
- Frames: `1`

**Expected totals**

| Algorithm | Hits | Faults |
|---|---:|---:|
| FIFO | 0 | 5 |
| LRU | 0 | 5 |
| Optimal | 0 | 5 |

## Test Case 3 – All references fit in frames
**Input**
- Page references: `1 2 3 1 2 3`
- Frames: `3`

**Expected totals**

| Algorithm | Hits | Faults |
|---|---:|---:|
| FIFO | 3 | 3 |
| LRU | 3 | 3 |
| Optimal | 3 | 3 |

Record the actual results from your own runs in your video/demo evidence and confirm that they match the expected totals.
