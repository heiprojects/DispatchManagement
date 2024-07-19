from django.db import models


class InterventionType(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)


    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['name'], name="intervention_unique_name")
        ]

    def __str__(self):
        return self.name
