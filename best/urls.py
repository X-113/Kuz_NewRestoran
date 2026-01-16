from django.urls import path
from . import views
from .auth_views import login, logout, registr

urlpatterns = [
    path("", views.index, name='home'),
    path("add-food/", views.add_food, name='add-food'),
    path("add-ctg/", views.add_ctg, name='add-ctg'),


    #auth.
    path("login/", login, name="login"),
    path("logout/", logout, name="logout"),
    path('registr/', registr, name="registr")
]





