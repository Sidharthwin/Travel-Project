from django.db import IntegrityError
from django.test import TestCase

from trips.models import Station


class StationTests(TestCase):
    fixtures = ["sample_stations"]

    def test_destinations_leave_out_bangalore_and_sort_by_name(self):
        codes = list(Station.objects.destinations().values_list("code", flat=True))
        self.assertEqual(codes, ["MAS", "MYS", "RMM"])

    def test_station_code_is_unique(self):
        with self.assertRaises(IntegrityError):
            Station.objects.create(code="RMM", name="Duplicate")
