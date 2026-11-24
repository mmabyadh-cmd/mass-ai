import json, os
class Memory:
    def __init__(self, path="memory.json"):
        self.path = path
        self.data = {}
        if os.path.exists(path):
            try:
                self.data = json.load(open(path))
            except:
                self.data = {}
    def remember(self, k, v):
        self.data[k] = v
        json.dump(self.data, open(self.path, "w"), indent=2, ensure_ascii=False)
    def recall(self, k, default=None):
        return self.data.get(k, default)
    def all(self):
        return self.data
