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
