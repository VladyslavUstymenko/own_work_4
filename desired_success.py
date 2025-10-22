from success import Success

class DesiredSuccess(Success):
    def __init__(self, subjects, desired_scores):
        super().__init__(subjects, desired_scores)

    def average_score(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)