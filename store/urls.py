from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path, include
from django.conf import settings
from .views import profile_views, product_views, page_views

#! Add dedicated pages for category and subcategory

urlpatterns = [
    # pages
    path('', page_views.home, name='home'),
    path('about/', page_views.about, name='about'),
    path('contact/', page_views.contact, name='contact'),
    path("search/", page_views.search_results, name="search_results"),
    
    # store
    path("products/", product_views.products, name="products"),
    path("products/<slug:slug>/", product_views.single_product, name="product_single"),
    
    # auth
    path("profile/", profile_views.profile, name="profile"),
   
    # extra
    path("preview-404/", page_views.preview_404, name="preview-404"),
    
]

