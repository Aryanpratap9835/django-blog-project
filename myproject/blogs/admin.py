from django.contrib import admin
from .models import Blog


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):

    list_display = ('title', 'slug', 'author', 'status')
    prepopulated_fields = {'slug': ('title',)} # This is the magic line

    # Columns visible in admin list page
    list_display = (
        'title',
        'author',
        'status',
        'published_at',
        'created_at',
        'updated_at'
    )

    # Right sidebar filters
    list_filter = (
        'status',
        'created_at',
        'published_at',
        'author'
    )

    # Search bar
    search_fields = (
        'title',
        'content',
        'author__username',   # works if ForeignKey user
    )

    # Default ordering
    ordering = ('-published_at',)

    # Auto slug from title (only if you add slug field later)
    # prepopulated_fields = {'slug': ('title',)}

    # Date navigation
    date_hierarchy = 'published_at'

    # Records per page
    list_per_page = 10

    # Editable directly from list page
    list_editable = ('status',)

    # Fields grouping inside edit page
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'content', 'author')
        }),

        ('Publication', {
            'fields': ('status', 'published_at')
        }),

        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    # Make timestamps readonly
    readonly_fields = ('created_at', 'updated_at')
    show_facets = True
   