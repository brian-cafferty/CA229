from django.urls import path
from . import views

urlpatterns = [
    path('titles/', views.TitleList.as_view(), name='titlelist'),
    path('info/', views.InfoList.as_view(), name='infolist'),
    path("titles/create", views.TitleCreate.as_view(), name="titlecreate"),
    path("titles/<pk>", views.TitleDetail.as_view(), name="titledetail"),
    path("titles/update/<pk>", views.TitleUpdate.as_view(), name="titleupdate"),
    path("titles/delete/<pk>", views.TitleDelete.as_view(), name="titledelete"),
    path("info/create", views.InfoCreate.as_view(), name="infocreate"),
    path("info/<pk>", views.InfoDetail.as_view(), name="infodetail"),
    path("info/update/<pk>", views.InfoUpdate.as_view(), name="infoupdate"),
    path("info/delete/<pk>", views.InfoDelete.as_view(), name="infodelete"),
]
