from django.contrib import admin

from portfolio.models import ContactMessage, Project, ProjectGalleryImage, Skill


class ProjectGalleryImageInline(admin.TabularInline):
    model = ProjectGalleryImage
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "status", "preview_media", "project_url", "order")
    list_editable = ("order",)
    list_filter = ("status", "category")
    search_fields = ("title", "category", "summary", "technologies")
    ordering = ("order", "id")
    inlines = (ProjectGalleryImageInline,)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "icon", "icon_image", "order")
    list_editable = ("order",)
    search_fields = ("name", "icon")
    ordering = ("order", "id")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    list_filter = ("created_at",)
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("created_at",)
