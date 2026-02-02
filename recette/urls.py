from django.urls import path
from .import views


app_name="recette"

urlpatterns = [
    path ('recettes',views.index,name='index'),
    path('detail/<int:id>',views.show,name='show')
]
