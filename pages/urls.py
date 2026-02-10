# pages/urls.py
from django.urls import path
from .views import home_page_view, AboutPageView

urlpatterns = [
    path("about/", AboutPageView.as_view(), name="about"), # class based view
    path("", home_page_view, name="home"), # fanction based view
]
