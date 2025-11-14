from . import views
from django.urls import path
urlpatterns=[path("home/",views.home,name="home"),
             path("header/",views.home,name="header"),
             path("login/",views.show_login,name="login"),
             path("signup/",views.show_signup,name="signup"),
             path("logout/",views.logout,name="logout")

             ]