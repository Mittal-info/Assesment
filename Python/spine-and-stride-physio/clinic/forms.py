import datetime
from django import forms
from .models import Booking, Service
from rules.checks import valid_phone, check_booking_rules, BookingRejected

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["name", "phone", "service", "date", "quantity", "home_visit"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Your full name"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "10-digit mobile number"}),
            "service": forms.Select(attrs={"class": "form-select"}),
            "quantity": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
            "home_visit": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not valid_phone(phone):
            raise forms.ValidationError("Enter a 10-digit mobile number starting with 6, 7, 8 or 9.")
        return phone

    def clean_date(self):
        booking_date = self.cleaned_data["date"]
        if booking_date < datetime.date.today():
            raise forms.ValidationError("Past dates are not allowed. Please choose today or a future date.")
        return booking_date

    def clean(self):
        cleaned = super().clean()
        service = cleaned.get("service")
        quantity = cleaned.get("quantity")
        home_visit = cleaned.get("home_visit", False)
        if service and quantity:
            try:
                check_booking_rules(service.treatment_type.type_no, quantity, home_visit)
            except BookingRejected as exc:
                self.add_error("quantity" if "Quantity" in str(exc) else "home_visit", str(exc))
        return cleaned


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ["code", "name", "treatment_type"]
        widgets = {
            "code": forms.NumberInput(attrs={"class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "treatment_type": forms.Select(attrs={"class": "form-select"}),
        }
