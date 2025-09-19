from django.urls import path
from . import views

urlpatterns = [
    path('', views.CategoryListView.as_view(), name='category_list'),
    path('category/<int:pk>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('category/create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('category/<int:pk>/update/', views.CategoryUpdateView.as_view(), name='category_update'),
    path('category/<int:pk>/delete/', views.CategoryDeleteView.as_view(), name='category_delete'),
    path('category/<int:pk>/upload/', views.upload_images, name='upload_images'),
    path('image/<int:pk>/delete/', views.delete_image, name='delete_image'),
    path('image/<int:pk>/download/', views.download_image, name='download_image'),
]