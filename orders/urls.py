from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard),
    path("api/orders/", views.order_list),
    path("api/summary/", views.summary),
]
