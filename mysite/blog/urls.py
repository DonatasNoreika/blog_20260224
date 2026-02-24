from django.urls import path
from . import views

urlpatterns = [
    path('', views.posts, name="posts"),
    path('userposts/', views.user_posts, name="userposts"),
    path('posts/<int:post_pk>/', views.post, name='post'),
    path('posts/create/', views.PostCreateView.as_view(), name="post_create"),
    path('posts/<int:pk>/update/', views.PostUpdateView.as_view(), name="post_update"),
    path('posts/<int:pk>/delete/', views.PostDeleteView.as_view(), name="post_delete"),
]
