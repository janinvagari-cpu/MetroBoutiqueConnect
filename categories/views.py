from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from accounts.permissions import staff_required

from .forms import CategoryForm
from .models import Category


def category_list_view(request):
    """Browse active fashion product groups with department and search filters."""
    categories = Category.objects.filter(is_active=True)
    selected_department = request.GET.get('department', '').strip()
    search_query = request.GET.get('q', '').strip()

    if selected_department:
        categories = categories.filter(department=selected_department)
    if search_query:
        categories = categories.filter(
            Q(name__icontains=search_query)
            | Q(tagline__icontains=search_query)
            | Q(description__icontains=search_query)
        )

    context = {
        'categories': categories,
        'departments': Category.Department.choices,
        'selected_department': selected_department,
        'search_query': search_query,
    }
    return render(request, 'categories/category_list.html', context)


def category_detail_view(request, slug):
    """Show a single fashion product group and its active catalog items."""
    category = get_object_or_404(Category, slug=slug, is_active=True)
    products = category.products.filter(is_active=True).order_by('name')
    return render(
        request,
        'categories/category_detail.html',
        {'category': category, 'products': products},
    )


@staff_required
def category_manage_view(request):
    """Staff console listing all fashion product groups including inactive ones."""
    categories = Category.objects.all()
    return render(request, 'categories/category_manage.html', {'categories': categories})


def _handle_category_form(request, instance=None):
    """Shared handler for staff category creation and updates."""
    is_editing = instance is not None
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            saved = form.save()
            verb = 'updated' if is_editing else 'created'
            messages.success(request, f'Fashion group "{saved.name}" was {verb}.')
            return redirect('categories:manage')
        messages.error(request, 'Please fix the validation errors below.')
    else:
        form = CategoryForm(instance=instance)

    return render(
        request,
        'categories/category_form.html',
        {'form': form, 'is_editing': is_editing, 'category': instance},
    )


@staff_required
def category_create_view(request):
    """Allow store staff/admins to create a new fashion product group."""
    return _handle_category_form(request)


@staff_required
def category_edit_view(request, slug):
    """Allow store staff/admins to edit an existing fashion product group."""
    category = get_object_or_404(Category, slug=slug)
    return _handle_category_form(request, instance=category)
