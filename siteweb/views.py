from django.shortcuts import render


def page(request, template_name):
    """Affiche les pages HTML existantes via Django."""
    return render(request, template_name)
