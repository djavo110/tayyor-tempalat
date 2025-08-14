from django.urls import path
from teml.views import *

urlpatterns = [
    path('', index, name='home'),
]