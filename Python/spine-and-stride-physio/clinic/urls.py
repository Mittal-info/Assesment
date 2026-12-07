from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("book/", views.book, name="book"),
    path("search/", views.search, name="search"),
    path("stats/", views.stats, name="stats"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("staff/", views.staff, name="staff"),
    path("staff/<int:pk>/status/", views.update_booking_status, name="update_booking_status"),
    path("services/add/", views.service_add, name="service_add"),
    path("services/<int:pk>/edit/", views.service_edit, name="service_edit"),
    path("services/<int:pk>/delete/", views.service_delete, name="service_delete"),
]
