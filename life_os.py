from datetime import datetime
def handle(text):
    t = text.lower()
    if "morning" in t or "briefing" in t:
        return f"Morning Briefing {datetime.now().strftime('%d %b %Y %H:%M')}: Weather: check search | Tasks: add with 'add task' | News: check search | Tip: Drink water."
    if "add task" in t:
        return f"To-Do Added: {text.replace('add task','').strip()}"
    if "remind" in t:
        return f"Reminder Set: {text}"
    if "travel" in t:
        return f"Travel Planner for {text}: Day1 Arrival+Food, Day2 Sightseeing, Day3 Shopping+Return. Tell budget for exact plan."
    if "ppt" in t:
        return f"PPT Maker: {text} -> Slides: 1 Title 2 Problem 3 Solution 4 Demo 5 Stack 6 Future. Use python-pptx in creator_skill."
    if "finance" in t:
        return "Finance OS: Connect Gmail to read bank emails, track spending."
    if "study" in t:
        return f"Study Planner: {text} -> Day1 Basics, Day2 Practice, Day3 Quiz, Day4 Revision."
    return f"Life OS: {text} -> Saved. Commands: morning briefing, add task, remind me, travel, finance, study, ppt"
