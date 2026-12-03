from django.urls import path
from forms_app.views import contatti, lista_contatti, modifica_contatto, elimina_contatto

app_name = "forms_app"
urlpatterns = [
    path('contattaci/', contatti, name='contatti'),
    path('lista_contatti/', lista_contatti, name='lista_contatti'),
    path('modifica-contatto/<int:pk>/', modifica_contatto, name='modifica-contatto'),
    path('elimina-contatto/<int:pk>/', elimina_contatto, name='elimina-contatto'),
]