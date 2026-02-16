from django.urls import path

from shared.views import first_page,test

app_name = 'shared'

urlpatterns = [
    path('', first_page, name='home'),
    path('test/',test),
]
