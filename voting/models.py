from django.db import models


class Candidate(models.Model):
    name = models.CharField(max_length=100)
    party = models.CharField(max_length=100)
    symbol = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Vote(models.Model):
    voter_id = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True
    )
    voter_name = models.CharField(max_length=100)
    candidate = models.ForeignKey(
        Candidate,
        on_delete=models.CASCADE
    )
    voted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.voter_name
    
class Voter(models.Model):
    voter_id = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.voter_id