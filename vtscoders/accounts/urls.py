from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('explore/', views.explore, name='explore'),
    path('developers/', views.developers, name='developers'),
    path('profile/', views.profile, name='profile'),
    path('pricing/', views.pricing, name='pricing'),
    path('explore/', views.explore, name='explore'),
    path('messages/', views.messages, name='messages'),
    path('joinscale/', views.joinscale, name='joinscale'),
    path('browsescale/', views.browsescale, name='browsescale'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]