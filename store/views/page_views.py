from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse
from typing import Optional

from store.models.store.category import Category
from store.models.store.product import Product
from store.models.store.subcategory import Subcategory

from django.db.models import Count

from store.config.pages import webpages


# ? pages
def home(request: HttpRequest) -> HttpResponse:
    featured_subcategories = Subcategory.objects.filter(is_featured=True)
    featured_products = Product.objects.filter(
        is_featured=True, is_active=True
    ).annotate(
        review_count=Count("reviews"),
    )

    return render(
        request,
        "store/pages/home.html",
        {
            "featured_subcategories": featured_subcategories,
            "featured_products": featured_products,
            "webpages": webpages,
        },
    )


def about(request: HttpRequest) -> HttpResponse:
    return render(request, "store/pages/about.html")


def contact(request: HttpRequest) -> HttpResponse:
    return render(request, "store/pages/contact.html")


# /search
def search_results(request: HttpRequest) -> HttpResponse:
    results = None

    query = request.GET.get("q")
    if query:
        results = Product.objects.filter(title__icontains=query)
    else:
        results = Product.objects.none()

    return render(
        request, "store/pages/search_results.html", {"results": results, "query": query}
    )


# ? error pages
# /404
def not_found_404(
    request: HttpRequest, exception: Optional[Exception] = None
) -> HttpResponse:
    return render(request, "store/pages/404.html", status=404)


# /preview-404
def preview_404(request: HttpRequest) -> HttpResponse:
    return not_found_404(request)
