from django.db import models

class Task(models.Model):

    cpu = models.IntegerField()

    data = models.FloatField()

    latency = models.FloatField()

    energy_saved = models.FloatField()

    throughput = models.FloatField()

    created = models.DateTimeField(auto_now_add=True)