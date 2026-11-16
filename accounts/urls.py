from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard_redirect, name='dashboard_redirect'),
    path('logout/', views.logout_view, name='logout'),
    path("notifications/", views.notifications, name="notifications"),
    path("admin-requests/", views.admin_requests, name="admin_requests"),
    path("admin-requests/<int:pet_id>/approve/", views.admin_approve_request, name="admin_approve_request"),
    path("admin-requests/<int:pet_id>/reject/", views.admin_reject_request, name="admin_reject_request"),
    path("admin-adoptions/", views.admin_adoption_requests, name="admin_adoption_requests"),
    path("admin-adoptions/<int:adoption_id>/approve/", views.admin_approve_adoption, name="admin_approve_adoption"),
    path("admin-adoptions/<int:adoption_id>/reject/", views.admin_reject_adoption, name="admin_reject_adoption"),
]
