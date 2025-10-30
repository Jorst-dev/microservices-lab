from django.core.management.base import BaseCommand
from categories.models import Category
from authors.models import Author
from posts.models import Post
from django.utils import timezone

class Command(BaseCommand):
    help = 'Seed blog data'

    def handle(self, *args, **kwargs):
        Category.objects.all().delete()
        Author.objects.all().delete()
        Post.objects.all().delete()
        # create categories
        cats = ['News','Tech','Life','Tutorial','Opinion']
        cats_objs = []
        for c in cats:
            cats_objs.append(Category.objects.create(name=c))
        # authors
        authors = []
        for i in range(3):
            authors.append(Author.objects.create(display_name=f'Author {i+1}', email=f'a{i+1}@mail.com'))
        # posts
        for i in range(30):
            Post.objects.create(
                title=f'Post {i+1}',
                body='Lorem ipsum ' * 50,
                author=authors[i % 3],
                category=cats_objs[i % 5],
                status='published' if i%4!=0 else 'draft',
                published_at=timezone.now()
            )
        self.stdout.write(self.style.SUCCESS('Seed completo'))
