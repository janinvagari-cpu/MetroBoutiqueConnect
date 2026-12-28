from django import forms

from accounts.forms import _apply_input_styles

from .models import Category

MAX_CATEGORY_IMAGE_BYTES = 3 * 1024 * 1024


class CategoryForm(forms.ModelForm):
    """Staff form for creating and updating fashion product groups."""

    class Meta:
        model = Category
        fields = (
            'name',
            'department',
            'tagline',
            'description',
            'image',
            'display_order',
            'is_active',
        )
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_styles(self.fields)

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        if len(name) < 2:
            raise forms.ValidationError('Group name must contain at least 2 characters.')
        qs = Category.objects.filter(name__iexact=name)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError('A fashion product group with this name already exists.')
        return name

    def clean_description(self):
        description = self.cleaned_data['description'].strip()
        if len(description) < 10:
            raise forms.ValidationError('Please provide a description of at least 10 characters.')
        return description

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image and getattr(image, 'size', 0) > MAX_CATEGORY_IMAGE_BYTES:
            raise forms.ValidationError('Category image must be 3 MB or smaller.')
        return image
