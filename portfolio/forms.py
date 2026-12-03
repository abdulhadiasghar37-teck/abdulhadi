from django import forms

from portfolio.models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(
                attrs={"autocomplete": "name", "minlength": 2, "maxlength": 120}
            ),
            "email": forms.EmailInput(
                attrs={"autocomplete": "email", "maxlength": 254}
            ),
            "subject": forms.TextInput(attrs={"minlength": 2, "maxlength": 160}),
            "message": forms.Textarea(attrs={"minlength": 10, "maxlength": 5000}),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if len(name) < 2:
            raise forms.ValidationError("Please enter a name between 2 and 120 characters.")
        return name

    def clean_subject(self):
        subject = self.cleaned_data["subject"].strip()
        if len(subject) < 2:
            raise forms.ValidationError("Please enter a subject between 2 and 160 characters.")
        return subject

    def clean_message(self):
        message = self.cleaned_data["message"].strip()
        if len(message) < 10:
            raise forms.ValidationError(
                "Your message needs to be between 10 and 5,000 characters."
            )
        return message
