from django.contrib import admin
from django.urls import path
from shop.views import home_view, partner_form, history_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home_view),
    path("partners/add/", partner_form, name="partner_add"),
    path("partners/<int:pk>/edit/", partner_form, name="partner_edit"),
    path("partners/<int:pk>/history/", history_view, name="partner_history"),
]