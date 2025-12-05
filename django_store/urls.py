"""
URL configuration for django_store project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from store.config.config import WebsiteSettings

from django.conf import settings
from django.conf.urls.static import static

handler404 = "store.views.page_views.not_found_404"

urlpatterns = [
    path('', include('store.urls')),  

    path('user/', include('allauth.urls')),  
    
    #! next big things to do:
    #! 1) gather login and signup functionality into one page
    #! 2) add google auth button -> and google auth
    
    path(WebsiteSettings.admin_url, admin.site.urls),
    path("__reload__/", include("django_browser_reload.urls")),
]

#? development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)