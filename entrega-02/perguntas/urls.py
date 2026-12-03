from django.urls import path
from django.contrib.auth import views as auth_views
from .views import view_cadastro, view_login
from . import views

app_name = 'perguntas'
urlpatterns = [
    path("", views.MainView.as_view(), name="index"),

    # central técnica (consultas e respostas)
    path("central-tecnica/", views.ComunidadeView.as_view(), name="comunidade"),
    path("central-tecnica/nova/", views.InserirPerguntaView.as_view(), name="inserir_pergunta"),
    path("central-tecnica/<int:pergunta_id>/", views.PerguntaView.as_view(), name="detalhe"),
    path("central-tecnica/<int:pergunta_id>/responder/",
         views.InserirRespostaView.as_view(), name="inserir_resposta"),
    path("central-tecnica/resposta/<int:resposta_id>/avaliar/", views.VotoView.as_view(), name="voto"),
    path('quem-somos/', views.QuemSomosView.as_view(), name='quem_somos'),
    path('home/', views.MainView.as_view(), name='home'),

    #partes login
    path('cadastro/', view_cadastro, name='cadastro'),
    path('login/', view_login, name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='perguntas:index'), name='logout'),
    path('assistente/', views.chat_operos, name='chat_operos'),
    path('registrar-video/', views.registrar_visualizacao_video, name='registrar_visualizacao_video'),

]