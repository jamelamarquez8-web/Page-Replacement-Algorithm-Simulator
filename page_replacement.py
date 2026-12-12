def fifo(pages, capacity):
    frames = []
    pointer = 0
    hits = 0
    faults = 0
    trace = []

    for page in pages:
        if page in frames:
            hits += 1
            status = "HIT"
        else:
            faults += 1
            status = "FAULT"
            if len(frames) < capacity:
                frames.append(page)
            else:
                frames[pointer] = page
                pointer = (pointer + 1) % capacity

        trace.append((page, frames.copy(), status))

    return trace, frames, hits, faults


def lru(pages, capacity):
    frames = []
    last_used = {}
    hits = 0
    faults = 0
    trace = []

    for index, page in enumerate(pages):
        if page in frames:
            hits += 1
            status = "HIT"
        else:
            faults += 1
            status = "FAULT"
            if len(frames) < capacity:
                frames.append(page)
            else:
                least_recent = min(frames, key=lambda p: last_used[p])
                frames[frames.index(least_recent)] = page

        last_used[page] = index
        trace.append((page, frames.copy(), status))

    return trace, frames, hits, faults


def optimal(pages, capacity):
    frames = []
    hits = 0
    faults = 0
    trace = []

    for index, page in enumerate(pages):
        if page in frames:
            hits += 1
            status = "HIT"
        else:
            faults += 1
            status = "FAULT"
            if len(frames) < capacity:
                frames.append(page)
            else:
                future = pages[index + 1:]
                next_use = {}

                for frame in frames:
                    if frame in future:
                        next_use[frame] = future.index(frame)
                    else:
                        next_use[frame] = float("inf")

                victim = max(frames, key=lambda p: next_use[p])
                frames[frames.index(victim)] = page

        trace.append((page, frames.copy(), status))

    return trace, frames, hits, faults


def display_results(name, result, total):
    trace, frames, hits, faults = result

    print("\n" + "=" * 68)
    print(name)
    print("=" * 68)
    print(f"{'Page':<10}{'Frame Contents':<32}{'Status'}")
    print("-" * 68)

    for page, frame, status in trace:
        frame_display = " ".join(str(x) for x in frame)
        print(f"{page:<10}{frame_display:<32}{status}")

    print("-" * 68)
    print("Final Frames:", frames)
    print("Total References:", total)
    print("Total Hits:", hits)
    print("Total Faults:", faults)
    print(f"Hit Percentage: {(hits / total) * 100:.2f}%")
    print(f"Fault Percentage: {(faults / total) * 100:.2f}%")


def main():
    print("=" * 68)
    print("             PAGE REPLACEMENT ALGORITHM SIMULATOR")
    print("=" * 68)

    try:
        reference = input(
            "\nEnter page reference string (e.g. 7 0 1 2 0 3 0 4): "
        )
        pages = [int(x) for x in reference.replace(",", " ").split()]

        if not pages:
            print("Error: Page reference string cannot be empty.")
            return

        capacity = int(input("Enter number of page frames: "))

        if capacity <= 0:
            print("Error: Number of frames must be positive.")
            return

        if any(page < 0 for page in pages):
            print("Error: Page numbers cannot be negative.")
            return

    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    total = len(pages)
    print("\nPage Reference String:", pages)
    print("Number of Frames:", capacity)

    fifo_result = fifo(pages, capacity)
    lru_result = lru(pages, capacity)
    optimal_result = optimal(pages, capacity)

    display_results("FIFO (First In, First Out)", fifo_result, total)
    display_results("LRU (Least Recently Used)", lru_result, total)
    display_results("OPTIMAL PAGE REPLACEMENT", optimal_result, total)

    print("\n" + "=" * 68)
    print("                    SIMULATION SUMMARY")
    print("=" * 68)
    print(f"{'Algorithm':<18}{'Hits':<12}{'Faults':<12}")
    print("-" * 42)

    for name, result in [
        ("FIFO", fifo_result),
        ("LRU", lru_result),
        ("Optimal", optimal_result)
    ]:
        _, _, hits, faults = result
        print(f"{name:<18}{hits:<12}{faults:<12}")

    print("=" * 68)
    print("Simulation completed successfully!")


if __name__ == "__main__":
    main()
