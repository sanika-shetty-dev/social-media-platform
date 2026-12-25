from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.urls import path
from socialposts import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.signin, name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('user/<str:username>/', views.home, name='profile'),
    path('follow/<str:username>/', views.follow, name='follow'),
    path('like/<int:post_id>/', views.like, name='like'),
    path('comment/<int:post_id>/', views.comment, name='comment'),
    path('bio/', views.edit_bio, name='edit_bio'),
]
