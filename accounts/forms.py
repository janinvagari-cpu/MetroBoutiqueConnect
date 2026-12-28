from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User

MAX_AVATAR_BYTES = 2 * 1024 * 1024


def _apply_input_styles(fields: dict) -> None:
    """Apply consistent CSS classes across form widgets."""
    for field in fields.values():
        widget = field.widget
        existing = widget.attrs.get('class', '')
        base_cls = 'form-checkbox' if isinstance(widget, forms.CheckboxInput) else 'form-control'
        widget.attrs['class'] = f'{existing} {base_cls}'.strip()


class CustomerRegistrationForm(UserCreationForm):
    """Public sign-up form restricted strictly to the customer role."""

    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    phone = forms.CharField(max_length=20, required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'phone')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_styles(self.fields)

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email address already exists.')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name'].strip()
        user.last_name = self.cleaned_data['last_name'].strip()
        user.phone = self.cleaned_data.get('phone', '').strip()
        user.role = User.Role.CUSTOMER
        user.is_staff = False
        user.is_superuser = False
        if commit:
            user.save()
        return user


class StoreLoginForm(AuthenticationForm):
    """Styled authentication form for customers, staff, and admins."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_styles(self.fields)


class ProfileUpdateForm(forms.ModelForm):
    """Authenticated user profile update form including optional avatar upload."""

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'phone', 'city', 'bio', 'avatar')
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_styles(self.fields)
        self.fields['email'].required = True

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        qs = User.objects.filter(email__iexact=email)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError('Another user is already registered with this email.')
        return email

    def clean_avatar(self):
        avatar = self.cleaned_data.get('avatar')
        if avatar and getattr(avatar, 'size', 0) > MAX_AVATAR_BYTES:
            raise forms.ValidationError('Avatar image must be 2 MB or smaller.')
        return avatar
