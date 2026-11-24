def handle(text):
    t = text.lower()
    if "play" in t:
        return f"Music: Playing {text.replace('play','')} on YouTube/Spotify (pywhatkit.playonyt)."
    if "movie" in t:
        return "Movie Suggester: Interstellar, Iron Man, 3 Idiots, KGF. Tell genre for 5 more."
    if "meme" in t:
        return "Meme Maker: Top: 'When MASS does homework' Bottom: 'Professor: How?'"
    if "roast" in t:
        return "Roast Mode: You are so smart, even MASS takes notes from you."
    if "story" in t or "joke" in t:
        return "Story: Once, a boy built an AI called MASS... and it became smarter than all AIs. Want part 2?"
    return f"Entertainment: {text} -> Commands: play [song], movie suggest, meme, roast me, story"
