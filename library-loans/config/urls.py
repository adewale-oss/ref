from django.urls import path

from library import views

urlpatterns = [
    path("overdue/", views.overdue),
]
