"""Seven-Day Desk-Break Plan — a day-by-day desk-break plan for office workers.

One routine per day, five minutes or less, no equipment. The week walks
down the body from the eyes to the hands, then ends in a full reset.
Every move is slow and gentle; nothing is forced, nothing is loaded.
"""

import os

PLAN = """The 7-Day Desk Rescue: one body part a day, five minutes, no equipment. Safety first: move slowly, never force a stretch, and stop any move that hurts.

Day 1 — Eyes, 10:40. Look at something 6 metres away for 20 seconds, blink slowly 10 times, then cover closed eyes with warm palms for 30 seconds.
Day 2 — Neck, 11:00. Sit tall, drop your right ear toward your right shoulder for 15 seconds, switch sides, then turn your head slowly left and right 5 times each.
Day 3 — Shoulders, 14:30. Roll both shoulders up, back and down 10 times, then squeeze your shoulder blades together for 5 seconds, release, repeat 5 times.
Day 4 — Back, 15:00. Stand, hands on hips, lean gently back for 5 seconds, then fold forward and let your arms hang for 20 seconds; repeat 3 times, knees soft.
Day 5 — Hips and legs, 10:40. Stand behind your chair, hold its back, lift one knee to hip height for 5 seconds, switch, 5 times each side; then sit and straighten one leg for 10 seconds, switch, 5 times each side.
Day 6 — Wrists and hands, 16:00. Stretch one arm out, palm up, pull the fingers gently back with the other hand for 15 seconds, switch; then make 10 slow fists, opening the fingers wide each time.
Day 7 — Full reset, any time. Breathe in for 4 counts, out for 6, for 2 minutes; then repeat one move from each of Days 1, 2 and 3 for 60 seconds each — eyes, neck, shoulders. Total: exactly 5 minutes."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN + "\n")
    print(PLAN)


if __name__ == "__main__":
    main()
