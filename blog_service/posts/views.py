from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator
from rest_framework import viewsets, mixins, filters
from .models import Post
from .serializers import PostListSerializer, PostDetailSerializer
from django_filters.rest_framework import DjangoFilterBackend

@method_decorator(cache_page(60), name="retrieve")   # cache detalle 60s
class PostViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = Post.objects.filter(status="published").select_related("author","category")
    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = ['title', 'body']
    pagination_class = None  # usar default PAGE_SIZE; omitir para permitir DRF pager

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return PostDetailSerializer
        return PostListSerializer
