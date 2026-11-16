from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # pets app
    path('', include('pets.urls')),

    # accounts app
    path('accounts/dashboard/', lambda request: redirect('dashboard')),
    path('accounts/', include('accounts.urls')),

    # django-allauth
    path('accounts/', include('allauth.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
