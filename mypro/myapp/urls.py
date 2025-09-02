from django.urls import path
from .views import home_view, edit_view, delete_view

urlpatterns = [
    path('', home_view, name='home'),
    path('edit/<str:doc_id>', edit_view, name='edit'),
    path('delete/<str:doc_id>', delete_view, name='delete'),
]
