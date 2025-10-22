from abc import ABC, abstractmethod

class Success:
    def __init__(self, subjects, scores):
        self.subjects = subjects
        self.scores = scores

    def average_score(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)