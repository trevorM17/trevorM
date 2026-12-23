from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group
from django.shortcuts import redirect, render


def is_administrator(user):
    return user.is_authenticated and (
        user.is_superuser or user.groups.filter(name="Administrator").exists()
    )


@login_required
@user_passes_test(is_administrator, login_url="login")
def register_user(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        role_name = request.POST.get("role", "Employee")
        if form.is_valid():
            user = form.save()
            group, _ = Group.objects.get_or_create(name=role_name)
            user.groups.add(group)
            messages.success(request, f"Created account for {user.username} ({role_name}).")
            return redirect("register_user")
    else:
        form = UserCreationForm()

    return render(request, "inventory/register_user.html", {"form": form})