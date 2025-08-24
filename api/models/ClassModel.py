from django.models import models
class Post(models.Model):
    content_title=models.CharField(max_length=100)
    content_body=models.TextField()
    content_type=models.CharField(max_length=50)
    published_date=models.DateTimeField(auto_now_add=True)
    conte_updated_date=models.DateTimeField(auto_now=True)
    is_published=models.BooleanField(default=False)
    class Meta:
        db_table="api_posts"  # plural name