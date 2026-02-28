from django.db import models
from django.utils import timezone
from django.conf import settings
from django.utils.text import slugify 
class publishedManager(models.Manager):
    def get_queryset(self):
        return (
            super().get_queryset().filter(status=Blog.Status.PUBLISHED)
        )
    def by_author(self,user):
        return (
            self.get_queryset().filter(author=user)
        )
class Blog(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    title = models.CharField(max_length=200)
    # Added the slug field here
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True)
    content = models.TextField()

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='blogs'
    )
    objects=models.Manager()
    published=publishedManager()

    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT
    )

    published_at = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Keep your Meta class here!
    class Meta:
        ordering = ['-published_at']
        indexes = [
            models.Index(fields=['-published_at']),
        ]

    def __str__(self):
        return self.title

    # Keep your automatic slug logic here!
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)