from rest_framework import serializers
from .models import Post

class PostDetailSerializer(serializers.ModelSerializer):
    author = serializers.SerializerMethodField()
    category = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ('id','title','slug','body','author','category','published_at','views')

    def get_author(self,obj):
        return {'id': obj.author.id, 'display_name': obj.author.display_name, 'email': obj.author.email}

    def get_category(self,obj):
        return {'id': obj.category.id, 'name': obj.category.name}


class AuthorSimpleSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    display_name = serializers.CharField()


class CategorySimpleSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()


class PostListSerializer(serializers.ModelSerializer):
    author = serializers.SerializerMethodField()
    category = serializers.SerializerMethodField()
    excerpt = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ('id','title','slug','excerpt','author','category','published_at')

    def get_author(self,obj):
        return {'id': obj.author.id, 'display_name': obj.author.display_name}

    def get_category(self,obj):
        return {'id': obj.category.id, 'name': obj.category.name}

    def get_excerpt(self,obj):
        return obj.body[:200]
