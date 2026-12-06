from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

from .forms import ContactForm, RegistrationForm, StyledAuthenticationForm


class PortfolioLoginView(LoginView):
    template_name = "registration/login.html"
    authentication_form = StyledAuthenticationForm
    redirect_authenticated_user = True



def register(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # A newly registered user is signed in and sent straight to the portfolio.
            login(request, user)
            messages.success(request, "Your account was created successfully. Welcome to the portfolio!")
            return redirect("home")
    else:
        form = RegistrationForm()

    return render(request, "registration/register.html", {"form": form})


@require_POST
def logout_view(request):
    from django.contrib.auth import logout
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect("login")


@login_required
def home(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your message has been saved.")
            return redirect("home")
        messages.error(request, "Please correct the form errors.")
    else:
        form = ContactForm()

    return render(request, "portfolio/home.html", {"form": form})


@login_required
def digital_clock(request):
    return render(request, "portfolio/digital_clock.html")


@login_required
def project_detail(request, slug):
    projects = {
        "resume-analysis": {
            "title": "AI Resume Analysis",
            "description": "An AI-powered web application concept for analyzing resumes and providing improvement suggestions.",
            "image": "images/resume-analysis.png",
            "github": "https://github.com/bailochanmalik1941-alt/ai-resume-analysier",
            "external": None,
        },
    }
    project = projects.get(slug)
    if project is None:
        from django.http import Http404
        raise Http404("Project not found")
    return render(request, "portfolio/project_detail.html", {"project": project})
