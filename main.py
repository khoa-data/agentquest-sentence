import os

SENTENCE = (
    "Add a streak-freeze item plus exclusive badges minted at 3, 7, and "
    "30-day check-in milestones, so players protect their progress and "
    "race toward the next badge, driving daily check-ins and badge mints."
)


def main():
    assert len(SENTENCE) <= 240, "Sentence exceeds 240 characters"
    output_dir = os.path.join(os.sep, "output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
