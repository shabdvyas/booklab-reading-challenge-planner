"""Reading Challenge Planner - turn a yearly book goal into a daily plan."""
import math
from datetime import date, timedelta


def plan(goal_books, avg_pages, minutes_per_day, wpm, start=None, days_off_per_week=1):
    start = start or date.today()
    total_pages = goal_books * avg_pages
    words = total_pages * 275
    total_hours = words / wpm / 60
    pages_per_day_at_pace = minutes_per_day * wpm / 275
    reading_days_needed = math.ceil(total_pages / pages_per_day_at_pace)
    # stretch calendar days to account for weekly rest days
    calendar_days = math.ceil(reading_days_needed * 7 / (7 - days_off_per_week))
    finish = start + timedelta(days=calendar_days)
    books_per_month = goal_books / max(calendar_days / 30.44, 0.1)
    return {
        "goal_books": goal_books, "total_pages": total_pages,
        "total_hours": round(total_hours, 1),
        "pages_per_reading_day": round(pages_per_day_at_pace, 1),
        "reading_days_needed": reading_days_needed,
        "calendar_days": calendar_days, "finish_date": finish.isoformat(),
        "books_per_month": round(books_per_month, 2),
        "feasible_in_year": calendar_days <= 365,
    }


def required_pace(goal_books, avg_pages, days_available, wpm, days_off_per_week=1):
    reading_days = days_available * (7 - days_off_per_week) / 7
    pages_day = goal_books * avg_pages / reading_days
    minutes_day = pages_day * 275 / wpm
    return round(pages_day, 1), round(minutes_day, 1)


def milestones(goal_books, start):
    """Quarter milestones with target dates assuming even pace over a year."""
    out = []
    for frac in (0.25, 0.5, 0.75, 1.0):
        out.append((f"{int(frac*100)}%", math.ceil(goal_books * frac),
                    (start + timedelta(days=int(365 * frac))).isoformat()))
    return out


def main():
    start = date(2027, 1, 1)
    print("=== Reading Challenge Planner ===\n")
    for goal, mins in [(12, 15), (24, 30), (52, 45), (100, 60)]:
        p = plan(goal, avg_pages=320, minutes_per_day=mins, wpm=230, start=start)
        verdict = "fits in a year" if p["feasible_in_year"] else "needs more time/day"
        print(f"Goal {goal:>3} books @ {mins} min/day: {p['total_pages']} pages, "
              f"{p['total_hours']}h total, finish {p['finish_date']} ({verdict})")
    pages, mins = required_pace(36, 320, 365, wpm=230)
    print(f"\nTo finish 36 books in 2027 (1 rest day/week): {pages} pages/day = {mins} min/day")
    print("\nMilestones for a 36-book year starting 2027-01-01:")
    for label, books, when in milestones(36, start):
        print(f"  {label:>4}: {books} books by {when}")
    # Catch-up check: behind schedule in June
    done_by_june, expected = 14, 36 * 181 / 365
    print(f"\nCatch-up check: {done_by_june} done by 30 June vs {expected:.1f} expected "
          f"-> {'ahead' if done_by_june >= expected else 'behind'} by {abs(done_by_june-expected):.1f} books")


if __name__ == "__main__":
    main()
