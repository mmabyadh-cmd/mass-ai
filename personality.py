PERSONALITIES = {"Professional":"Clear, concise.","Friend":"Warm, funny.","JARVIS":"Witty, Iron Man style.","Friday":"Smart, calm.","Roast":"Funny roast mode.","Silent":"Short answers only."}
def get_personality(name):
    return PERSONALITIES.get(name, "Friend")
