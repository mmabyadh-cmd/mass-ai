from memory import Memory
import search_skill, coding_skill, system_skill, web_skill, robot_skill, life_os, creator_skill, entertainment_skill, security_skill

class MASSBrain:
    def __init__(self, mem=None):
        self.mem = mem or Memory()
        self.mem.remember("creator", "M2A")
    def help_text(self):
        return "MASS COMMANDS: search | code | open app | morning briefing | robot | play | remember | help"
    def handle(self, text):
        t = text.lower().strip()
        self.mem.remember("last_command", text)
        if any(k in t for k in ["search","weather","gold","crypto","news","cricket","wikipedia","calculate","pdf","youtube","fact check"]):
            return search_skill.handle(text)
        if any(k in t for k in ["code","debug","python","arduino code","github","explain code","convert code"]):
            return coding_skill.handle(text)
        if any(k in t for k in ["open ","screenshot","volume","brightness","wifi","shutdown","restart","lock","clean","file","clipboard"]):
            return system_skill.handle(text)
        if any(k in t for k in ["email","gmail","whatsapp","telegram","instagram","linkedin","price track","form fill","book","scrape"]):
            return web_skill.handle(text)
        if any(k in t for k in ["morning","task","remind","calendar","travel","finance","study","meeting","ppt","resume"]):
            return life_os.handle(text)
        if any(k in t for k in ["robot","arduino","esp32","raspberry","drone","smart home","lights","3d printer","sensor"]):
            return robot_skill.handle(text)
        if any(k in t for k in ["face unlock","intruder","what is on my desk","gesture","cctv","object"]):
            return security_skill.handle(text)
        if any(k in t for k in ["website","video edit","thumbnail","poster","logo"]):
            return creator_skill.handle(text)
        if any(k in t for k in ["play","music","movie","game","meme","roast","story","joke"]):
            return entertainment_skill.handle(text)
        if t.startswith("remember "):
            fact = text[9:]
            self.mem.remember("fact_" + str(len(self.mem.all())), fact)
            return f"Remembered: {fact}"
        if "what do you remember" in t:
            return f"Memory: {self.mem.all()}"
        if "personality" in t:
            return "Personality switched."
        return search_skill.handle(text)
