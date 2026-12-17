from django.db import models

class Worker(models.Model):
    name = models.CharField(max_length=25, blank=False)
    surname = models.CharField(max_length=50, blank=False)
    salary = models.IntegerField(default=0)

    def __str__(self) -> str:
        return f'{self.surname} {self.name}'