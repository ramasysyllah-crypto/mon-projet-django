from django.urls import path

from . import views

urlpatterns = [
    path("", views.page, {"template_name": "index.html"}, name="home"),
    # Compatibilité avec les liens déjà présents dans les pages du site.
    path("index.html", views.page, {"template_name": "index.html"}),
    path("electronique/", views.page, {"template_name": "electronique.html"}, name="electronique"),
    path("electronique.html", views.page, {"template_name": "electronique.html"}),
    path("materiaux/", views.page, {"template_name": "materiaux.html"}, name="materiaux"),
    path("materiaux.html", views.page, {"template_name": "materiaux.html"}),
    path("peinture/", views.page, {"template_name": "peinture.html"}, name="peinture"),
    path("peinture.html", views.page, {"template_name": "peinture.html"}),
    path("pieces/", views.page, {"template_name": "pieces.html"}, name="pieces"),
    path("pieces.html", views.page, {"template_name": "pieces.html"}),
]
