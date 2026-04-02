from rest_framework import generics, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination
from .models import JobPosting
from .serializers import JobPostingSerializer
from django.views.generic import TemplateView

class DemoDashboardView(TemplateView):
    template_name = 'content/demo.html'

class JobPostingPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class JobPostingListAPIView(generics.ListAPIView):
    queryset = JobPosting.objects.all()
    serializer_class = JobPostingSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = JobPostingPagination
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['location']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at']
    ordering = ['-created_at']

class JobPostingDetailAPIView(generics.RetrieveAPIView):
    queryset = JobPosting.objects.all()
    serializer_class = JobPostingSerializer
    permission_classes = [permissions.AllowAny]
