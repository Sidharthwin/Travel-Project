from django.db import models


class StationQuerySet(models.QuerySet):
    def destinations(self):
        """Stations a traveller can choose: everything except Bangalore."""
        return self.filter(is_bangalore=False).order_by("name")


class Station(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    is_bangalore = models.BooleanField(default=False)

    objects = StationQuerySet.as_manager()

    def __str__(self):
        return self.name
