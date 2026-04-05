from django.db import models


class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")

    def __str__(self):
        return self.question_text


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text


class VolleyPlayer(models.Model):
    POSITION_CHOICES = [
        ("Setter", "Setter"),
        ("Outside Hitter", "Outside Hitter"),
        ("Opposite", "Opposite"),
        ("Middle Blocker", "Middle Blocker"),
        ("Libero", "Libero"),
        ("Defensive Specialist", "Defensive Specialist"),
    ]

    name = models.CharField(max_length=120)
    date_joined = models.DateField()
    position = models.CharField(max_length=40, choices=POSITION_CHOICES)
    salary_payment = models.DecimalField(max_digits=10, decimal_places=2)
    contact_person = models.CharField(max_length=120)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
