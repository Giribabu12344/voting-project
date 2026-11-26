from django.contrib import admin
from django.urls import path
from voting.views import home, register, results, voter_login, voter_logout, dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('register/', register, name='register'),
    path('results/', results, name='results'),
    path('login/', voter_login, name='voter_login'),
    path('logout/', voter_logout, name='voter_logout'),
    path('dashboard/', dashboard, name='dashboard'),
]