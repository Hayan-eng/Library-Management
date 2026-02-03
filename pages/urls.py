from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # Home page
    path('books', views.books, name='books'),  # Books page
    path('update/<int:id>', views.update, name='update'),  # update page
    path('delete/<int:id>', views.delete, name='delete'),  # delete page
    
]   

