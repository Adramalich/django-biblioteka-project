from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.book_list, name='catalog_list'),
    path('library/', views.library_list, name='library_list'),
    path('library_guest/', views.library_list_guest, name='library_list_guest'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('book/<int:book_id>/update-status/', views.update_reading_status, name='update_reading_status'),
    path('book/<int:book_id>/remove/', views.remove_from_library, name='remove_from_library'),
    path('book/<int:book_id>/add/', views.add_to_library, name='add_to_library'),
    path('<slug:category_slug>/', views.book_list, name='book_list_by_category'),
    path('<int:id>/<slug:slug>', views.book_detail, name='book_detail'),
]