from django import forms
from django.utils import timezone

from .models import Station


class TripSearchForm(forms.Form):
    # Checked against every station, so Bangalore can have its own message.
    destination = forms.ModelChoiceField(
        queryset=Station.objects.all(),
        to_field_name="code",
        error_messages={
            "required": "Choose a destination.",
            "invalid_choice": "Choose a destination from the list.",
        },
    )
    date = forms.DateField(
        label="Travel date",
        input_formats=["%Y-%m-%d"],
        widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
        error_messages={
            "required": "Enter a travel date.",
            "invalid": "Enter a valid date.",
        },
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # The list itself offers only real destinations.
        self.fields["destination"].widget.choices = [
            ("", "Choose a station"),
            *Station.objects.destinations().values_list("code", "name"),
        ]

    def clean_destination(self):
        destination = self.cleaned_data["destination"]
        if destination.is_bangalore:
            raise forms.ValidationError("Choose a destination other than Bangalore.")
        return destination

    def clean_date(self):
        travel_date = self.cleaned_data["date"]
        # localdate() is today in India, because of TIME_ZONE.
        if travel_date < timezone.localdate():
            raise forms.ValidationError("Choose today or a later date.")
        return travel_date
