"""Seven-Day Desk-Break Plan entry for make.fun.

Writes one short text (under 1000 characters) to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output): a day-by-day seven-day desk-break
plan for office workers, one routine per day of five minutes or less,
no equipment, with stretches, eye rest, posture work and a breathing
reset each day. Standard library only; deterministic output.
"""

import os

PLAN = """7-Day Desk-Break Plan: 5 min/day, no equipment, at your desk. Move gently; stop if it hurts.

Day 1 Neck, 10:30am: shoulder rolls x10; ear to shoulder 15s/side; chin tucks x10. Eyes: gaze far 20s. Breathe 4 in, 6 out x4.
Day 2 Shoulders, 11am: shrug 5s, drop x5; arm across chest 20s/side; blades together x5. Eyes: slow blinks x10. Breathe 4 in, 6 out x4.
Day 3 Upper back, 2pm: clasp hands, reach forward 20s; hands behind back, lift 10s x3. Eyes: far then near x5. Breathe 4 in, 6 out x4.
Day 4 Lower back, 3pm: arch/round lower back x8; knee lifts x10; ankle circles x10. Eyes: closed 20s. Breathe 4 in, 6 out x4.
Day 5 Wrists, 10:30am: wrist circles x10 each way; fingers wide x5; prayer stretch 15s. Eyes: gaze far 20s. Breathe 4 in, 6 out x4.
Day 6 Legs, 2:30pm: calf raises x10; march x10; side bend 10s/side. Eyes: slow blinks x10. Breathe 4 in, 6 out x4.
Day 7 Reset, 4pm: favourite Day 1-6 move, 1 min; shoulder rolls x10; chin tucks x10. Eyes: gaze far 20s. Breathe 4 in, 6 out x6."""


def main():
    if not 1 <= len(PLAN) <= 1000:
        raise ValueError(f"plan must be 1-1000 chars, got {len(PLAN)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
