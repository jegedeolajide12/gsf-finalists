from django.urls import path

from .views import HomePageView, AboutPageView, finalist_detail, print_qr_codes, dashboard, delete_finalist

urlpatterns = [
    path("", HomePageView.as_view(), name="home"),
    path("about/", AboutPageView.as_view(), name="about"),
    path('finalists/<slug:slug>/', finalist_detail, name='finalist_detail'),
    path('print-qr/', print_qr_codes, name='print_qr_codes'),
    path('dashboard/', dashboard, name='dashboard'),
    path('delete-finalist/<int:pk>/', delete_finalist, name='delete_finalist'),
]
