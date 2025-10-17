from django.urls import path
from .views import album_list,upload


# URLconf
urlpatterns = [
    path('', view=album_list, name='album_list'),
    path('form_up/', view=upload, name='upload')]