from django.urls import path
from . import views

urlpatterns = [
    path('',views.user_login),
    path('register/',views.register),
    path('dashboard/',views.dashboard),
    path('delete/<int:id>/',views.delete_task),
    path('logout/',views.logout_user)
]