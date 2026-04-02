from django.urls import path
from .views import JobPostingListAPIView, JobPostingDetailAPIView, DemoDashboardView

urlpatterns = [
    path('', DemoDashboardView.as_view(), name='demo-dashboard'),
    path('jobs/', JobPostingListAPIView.as_view(), name='jobposting-list'),
    path('jobs/<int:pk>/', JobPostingDetailAPIView.as_view(), name='jobposting-detail'),
    path('articles/', JobPostingListAPIView.as_view(), name='legacy-article-list'),
    path('articles/<int:pk>/', JobPostingDetailAPIView.as_view(), name='legacy-article-detail'),
]
