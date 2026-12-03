from pathlib import Path
import re

from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils.html import format_html


class Project(models.Model):
    STATUS_CHOICES = [
        ("live", "Live"),
        ("draft", "Draft"),
    ]
    PREVIEW_STYLES = [
        ("p1", "Green"),
        ("p2", "Sand"),
        ("p3", "Sage"),
        ("p4", "Yellow"),
    ]

    title = models.CharField(max_length=160)
    category = models.CharField(max_length=120)
    summary = models.TextField(max_length=1000, blank=True)
    technologies = models.CharField(
        max_length=500,
        blank=True,
        help_text="Enter technology tags separated by commas, e.g. Python, Django.",
    )
    project_url = models.URLField(blank=True, verbose_name="project link")
    status = models.CharField(max_length=5, choices=STATUS_CHOICES, default="draft")
    preview_media = models.FileField(
        upload_to="projects/previews/",
        blank=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=["jpg", "jpeg", "png", "gif", "webp", "mp4", "webm"]
            )
        ],
        help_text="Optional image, GIF, or video (JPG, PNG, GIF, WebP, MP4, WebM).",
    )
    preview_style = models.CharField(
        max_length=2,
        choices=PREVIEW_STYLES,
        default="p1",
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "project"
        verbose_name_plural = "projects"

    def __str__(self):
        return self.title

    @property
    def technology_tags(self):
        return [
            technology.strip()
            for technology in self.technologies.split(",")
            if technology.strip()
        ]

    @property
    def preview_is_video(self):
        return Path(self.preview_media.name).suffix.lower() in {".mp4", ".webm"}


class ProjectGalleryImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="gallery_images",
    )
    image = models.ImageField(
        upload_to="projects/galleries/",
        validators=[
            FileExtensionValidator(
                allowed_extensions=["jpg", "jpeg", "png", "gif", "webp"]
            )
        ],
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "gallery image"
        verbose_name_plural = "gallery images"

    def __str__(self):
        return f"{self.project.title} gallery image {self.order + 1}"


class Skill(models.Model):
    name = models.CharField(max_length=80)
    icon = models.TextField(
        max_length=500,
        blank=True,
        verbose_name="icon code or text",
        help_text=(
            "Paste Font Awesome markup or classes (fa-brands fa-shopify), "
            "or a short text/emoji. Leave blank when uploading an image."
        ),
    )
    icon_image = models.ImageField(
        upload_to="skills/icons/",
        blank=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=["jpg", "jpeg", "png", "gif", "webp"]
            )
        ],
        help_text="Optional logo image (JPG, PNG, GIF, or WebP).",
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "skill card"
        verbose_name_plural = "skill cards"

    def __str__(self):
        return self.name

    def clean(self):
        super().clean()
        if not self.icon and not self.icon_image:
            raise ValidationError(
                {"icon": "Enter an icon code or text, or upload an icon image."}
            )

    @property
    def icon_markup(self):
        icon_code = self.icon.strip()
        tag_match = re.fullmatch(
            r"""<i\s+class=(["'])([\w -]+)\1\s*>\s*</i>""",
            icon_code,
            flags=re.IGNORECASE,
        )
        class_code = tag_match.group(2) if tag_match else icon_code
        class_names = class_code.split()

        if (
            class_names
            and any(class_name.startswith("fa-") for class_name in class_names)
            and all(
                re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]*", class_name)
                for class_name in class_names
            )
        ):
            return format_html(
                '<i class="{}" aria-hidden="true"></i>',
                " ".join(class_names),
            )
        return None


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(max_length=254)
    subject = models.CharField(max_length=160)
    message = models.TextField(max_length=5000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "contact message"
        verbose_name_plural = "contact messages"

    def __str__(self):
        return f"{self.subject} — {self.name}"
