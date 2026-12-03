from django.urls import path
from . import views
app_name = 'app_operos' 

urlpatterns = [
    path("", views.index, name="index"),
    path('solicitar/', views.solicitar_servico, name='solicitar_servico'),
    path('diagnostico/', views.diagnostico, name='diagnostico'),
    path('diagnostico/resultado/', views.diagnostico_resultado, name='diagnostico_resultado'),
]
