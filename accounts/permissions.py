from functools import wraps

from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def _role_required(predicate, denied_message: str):
    """Build a decorator requiring authentication plus a role predicate."""

    def decorator(view_func):
        @login_required
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            if not predicate(request.user):
                return render(
                    request,
                    '403.html',
                    {'denied_message': denied_message},
                    status=403,
                )
            return view_func(request, *args, **kwargs)

        return _wrapped

    return decorator


staff_required = _role_required(
    lambda user: user.is_staff_member,
    'This area is restricted to MetroBoutiqueConnect store staff and administrators.',
)

admin_required = _role_required(
    lambda user: user.is_admin_role,
    'This area is restricted to MetroBoutiqueConnect store administrators.',
)
