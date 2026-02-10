# django_project/urls.py

from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("pages.urls")),  # include the urls from the pages app
]
