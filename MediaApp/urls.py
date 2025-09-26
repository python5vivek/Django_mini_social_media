from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='Home'),
    path('signup', views.Login,name='signup_'),
    path("profile/<username>",views.profile,name="profile/<username>"),
    path("login",views.Signup,name="login"),
    path("delete_post/<id>",views.delete_post),
    path("logout",views.Logout),
    path("follow/<username>",views.follow),
    path("like/<id>",views.like_p)
]