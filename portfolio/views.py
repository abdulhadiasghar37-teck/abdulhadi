from django.contrib import messages
from django.db.models import Case, IntegerField, Value, When
from django.shortcuts import redirect, render

from portfolio.forms import ContactMessageForm
from portfolio.models import Project, Skill
from portfolio.site_content import ABOUT_FOCUS, NAV_ITEMS, PROFILE, SERVICES


def home(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your message has been received. Thank you for reaching out.",
            )
            return redirect("home")
    else:
        form = ContactMessageForm()

    return render(
        request,
        "portfolio/home.html",
        {
            "form": form,
            "nav_items": NAV_ITEMS,
            "profile": PROFILE,
            "services": SERVICES,
            "about_focus": ABOUT_FOCUS,
            "projects": Project.objects.prefetch_related("gallery_images").order_by(
                Case(
                    When(status="live", then=Value(0)),
                    default=Value(1),
                    output_field=IntegerField(),
                ),
                "order",
                "id",
            ),
            "skills": Skill.objects.all(),
        },
    )
