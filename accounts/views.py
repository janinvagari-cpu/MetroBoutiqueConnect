from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render

from .forms import CustomerRegistrationForm, ProfileUpdateForm, StoreLoginForm


def register_view(request):
    """Register a new storefront customer account."""
    if request.user.is_authenticated:
        return redirect('accounts:profile')

    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to MetroBoutiqueConnect, {user.first_name or user.username}!')
            return redirect('accounts:profile')
        messages.error(request, 'Please correct the highlighted errors to create your account.')
    else:
        form = CustomerRegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


class StoreLoginView(LoginView):
    """Login view supporting customer and staff/admin users."""

    template_name = 'accounts/login.html'
    authentication_form = StoreLoginForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        messages.success(self.request, f'Signed in as {form.get_user().username}.')
        return super().form_valid(form)


class StoreLogoutView(LogoutView):
    """POST-only logout view with confirmation flash message."""

    def dispatch(self, request, *args, **kwargs):
        if request.method == 'POST' and request.user.is_authenticated:
            messages.info(request, 'You have been signed out.')
        return super().dispatch(request, *args, **kwargs)


@login_required
def profile_view(request):
    """Display and update the logged-in user profile."""
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated.')
            return redirect('accounts:profile')
        messages.error(request, 'Could not save profile changes. Please review the form.')
    else:
        form = ProfileUpdateForm(instance=request.user)

    return render(request, 'accounts/profile.html', {'form': form})


def roles_overview_view(request):
    """Explain customer, store staff, and store admin capabilities."""
    role_matrix = [
        {
            'role': 'Customer',
            'badge': 'Shopper Access',
            'summary': 'Browse fashion product groups, manage profile & avatar, save wishlist items, build bag, and track orders.',
            'permissions': ['Public catalog & promotions', 'Profile & avatar upload', 'Wishlist, Cart & Orders'],
        },
        {
            'role': 'Store Staff',
            'badge': 'Operations Access',
            'summary': 'Curate fashion product groups, update merchandise details, monitor inventory levels, and handle inquiries.',
            'permissions': ['All Customer capabilities', 'Create & edit fashion groups', 'Inventory & Staff Portal access'],
        },
        {
            'role': 'Store Admin',
            'badge': 'Full Governance',
            'summary': 'Oversee store configuration, staff assignments, promotions governance, and Django Admin control.',
            'permissions': ['All Store Staff capabilities', 'User & role administration', 'Full Django Admin access'],
        },
    ]
    return render(request, 'accounts/roles.html', {'role_matrix': role_matrix})
