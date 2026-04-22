class ReflectionState:
    def __init__(self):
        self.answers = {}
        self.visited_nodes = []

        self.scores = {
            "victim": 0,
            "victor": 0,
            "entitlement": 0,
            "contribution": 0,
            "self": 0,
            "other": 0
        }

    def record_answer(self, node_id, answer_label):
        self.answers[node_id] = answer_label

    def visit(self, node_id):
        self.visited_nodes.append(node_id)

    def add_signals(self, signals):
        if not signals:
            return

        for key, value in signals.items():
            if key in self.scores:
                self.scores[key] += value

    def dominant_locus(self):
        if self.scores["victim"] > self.scores["victor"]:
            return "victim"
        elif self.scores["victor"] > self.scores["victim"]:
            return "victor"
        return "tie"

    def dominant_orientation(self):
        if self.scores["entitlement"] > self.scores["contribution"]:
            return "entitlement"
        elif self.scores["contribution"] > self.scores["entitlement"]:
            return "contribution"
        return "tie"

    def dominant_radius(self):
        if self.scores["self"] > self.scores["other"]:
            return "self"
        elif self.scores["other"] > self.scores["self"]:
            return "other"
        return "tie"