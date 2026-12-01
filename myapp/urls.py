from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path("",views.signup,name="signup"),
    path("login/",views.login,name="login"),
    path("index/",views.index,name="index"),
    path("about/",views.about,name="about"),
    path("service/",views.service,name="service"),
    path("project/",views.project,name="project"),
    path("feature/",views.feature,name="feature"),
    path("team/",views.team,name="team"),
    path("testimonial/",views.testimonial,name="testimonial"),
    path("contact/",views.contact,name="contact"),
    path("updateprofile/",views.updateprofile,name="updateprofile"),
    path("logout/",views.userlogout,name="logout"),
    path('test500/', views.test500),
]   
