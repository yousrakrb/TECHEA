from django.db import models
from django.contrib.auth.models import User
from papers.models import Paper

class Review(models.Model):
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE)
    paper = models.ForeignKey(Paper, on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.IntegerField()

    def __str__(self):
        return f"{self.paper.title} - {self.reviewer.username}"
