from django import forms

from accounts.forms import _apply_input_styles

from .models import StoreInquiry


class StoreInquiryForm(forms.ModelForm):
    """Validated contact form for customer and boutique inquiries."""

    class Meta:
        model = StoreInquiry
        fields = ('name', 'email', 'inquiry_type', 'subject', 'message')
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_styles(self.fields)

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        if len(name) < 2:
            raise forms.ValidationError('Please enter your full name (at least 2 characters).')
        return name

    def clean_subject(self):
        subject = self.cleaned_data['subject'].strip()
        if len(subject) < 4:
            raise forms.ValidationError('Subject must be at least 4 characters long.')
        return subject

    def clean_message(self):
        message = self.cleaned_data['message'].strip()
        if len(message) < 10:
            raise forms.ValidationError('Please provide at least 10 characters in your message.')
        return message
