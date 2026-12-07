from django.contrib import admin
from django.conf import settings

from portfolio.models import ContactMessage, Project, ProjectGalleryImage, Skill


class ProjectGalleryImageInline(admin.TabularInline):
    model = ProjectGalleryImage
    extra = 1

    def get_readonly_fields(self, request, obj=None):
        return ("image",) if settings.ON_VERCEL else super().get_readonly_fields(request, obj)

    def has_add_permission(self, request, obj):
        return not settings.ON_VERCEL and super().has_add_permission(request, obj)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "status", "preview_media", "project_url", "order")
    list_editable = ("order",)
    list_filter = ("status", "category")
    search_fields = ("title", "category", "summary", "technologies")
    ordering = ("order", "id")
    inlines = (ProjectGalleryImageInline,)

    def get_readonly_fields(self, request, obj=None):
        return ("preview_media",) if settings.ON_VERCEL else super().get_readonly_fields(request, obj)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "icon", "icon_image", "order")
    list_editable = ("order",)
    search_fields = ("name", "icon")
    ordering = ("order", "id")

    def get_readonly_fields(self, request, obj=None):
        return ("icon_image",) if settings.ON_VERCEL else super().get_readonly_fields(request, obj)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    list_filter = ("created_at",)
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("created_at",)
