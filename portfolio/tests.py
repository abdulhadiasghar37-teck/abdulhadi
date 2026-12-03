from io import BytesIO
from tempfile import TemporaryDirectory

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from portfolio.models import ContactMessage, Project, ProjectGalleryImage, Skill


class PortfolioPageTests(TestCase):
    def test_homepage_renders_portfolio_sections(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Abdul Hadi")
        self.assertContains(response, 'id="projects"')
        self.assertContains(response, 'id="contact"')
        self.assertContains(response, "csrfmiddlewaretoken")
        self.assertContains(response, "Shopify Store Customization")

    def test_skill_cards_can_be_created_and_updated_in_admin(self):
        user = get_user_model().objects.create_superuser(
            username="skill-admin",
            email="skill-admin@example.com",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.post(
            reverse("admin:portfolio_skill_add"),
            {"name": "TypeScript", "icon": "TS", "order": 12, "_save": "Save"},
        )

        self.assertEqual(response.status_code, 302)
        skill = Skill.objects.get(name="TypeScript")

        response = self.client.get(reverse("home"))
        self.assertContains(response, 'data-testid="skill-typescript"')
        self.assertContains(response, '<span class="skill-mark" aria-hidden="true">TS</span>', html=True)

        response = self.client.post(
            reverse("admin:portfolio_skill_change", args=[skill.pk]),
            {"name": "TypeScript 5", "icon": "TS5", "order": 12, "_save": "Save"},
        )

        self.assertEqual(response.status_code, 302)
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'data-testid="skill-typescript-5"')
        self.assertContains(response, '<span class="skill-mark" aria-hidden="true">TS5</span>', html=True)

    def test_skill_card_image_can_be_uploaded_in_admin(self):
        user = get_user_model().objects.create_superuser(
            username="skill-image-admin",
            email="skill-image-admin@example.com",
            password="test-password",
        )
        self.client.force_login(user)

        image_buffer = BytesIO()
        Image.new("RGB", (32, 32), color="green").save(image_buffer, format="PNG")

        with TemporaryDirectory() as media_root, override_settings(MEDIA_ROOT=media_root):
            response = self.client.post(
                reverse("admin:portfolio_skill_add"),
                {
                    "name": "React",
                    "icon": "",
                    "icon_image": SimpleUploadedFile(
                        "react.png",
                        image_buffer.getvalue(),
                        content_type="image/png",
                    ),
                    "order": 12,
                    "_save": "Save",
                },
            )

            self.assertEqual(response.status_code, 302)
            response = self.client.get(reverse("home"))

        self.assertContains(response, 'data-testid="skill-react"')
        self.assertContains(
            response,
            '<img class="skill-mark skill-image" src="/media/skills/icons/react.png" alt="" aria-hidden="true">',
            html=True,
        )

    def test_font_awesome_markup_is_rendered_as_an_icon(self):
        user = get_user_model().objects.create_superuser(
            username="font-awesome-admin",
            email="font-awesome-admin@example.com",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.post(
            reverse("admin:portfolio_skill_add"),
            {
                "name": "Shopify",
                "icon": '<i class="fa-brands fa-shopify"></i>',
                "order": 12,
                "_save": "Save",
            },
        )

        self.assertEqual(response.status_code, 302)
        response = self.client.get(reverse("home"))
        self.assertContains(
            response,
            '<i class="fa-brands fa-shopify" aria-hidden="true"></i>',
            html=True,
        )

    def test_project_created_in_admin_is_rendered_with_tags_and_link(self):
        user = get_user_model().objects.create_superuser(
            username="project-admin",
            email="admin@example.com",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.post(
            reverse("admin:portfolio_project_add"),
            {
                "title": "Python Django Project",
                "category": "Web Application",
                "summary": "A test project.",
                "technologies": "Python, Django",
                "project_url": "https://example.com/project",
                "status": "live",
                "preview_style": "p1",
                "order": 0,
                "gallery_images-TOTAL_FORMS": "0",
                "gallery_images-INITIAL_FORMS": "0",
                "gallery_images-MIN_NUM_FORMS": "0",
                "gallery_images-MAX_NUM_FORMS": "1000",
                "_save": "Save",
            },
        )

        self.assertEqual(response.status_code, 302)
        project = Project.objects.get(title="Python Django Project")
        self.assertEqual(project.technology_tags, ["Python", "Django"])

        response = self.client.get(reverse("home"))
        self.assertContains(response, "Python Django Project")
        self.assertContains(response, '<span class="tag">Python</span>', html=True)
        self.assertContains(response, '<span class="tag">Django</span>', html=True)
        self.assertContains(response, 'href="https://example.com/project"')
        self.assertContains(
            response,
            '<a class="project-preview-link" href="https://example.com/project" target="_blank" rel="noopener noreferrer" aria-label="View Python Django Project project">',
        )
        self.assertContains(response, '<span class="project-status project-status-live">Live</span>')

    def test_draft_p4_preview_opens_gallery_with_draft_badge(self):
        project = Project.objects.create(
            title="Draft Portfolio",
            category="Web Application",
            preview_style="p1",
            status="draft",
        )

        with TemporaryDirectory() as media_root, override_settings(MEDIA_ROOT=media_root):
            ProjectGalleryImage.objects.create(
                project=project,
                image=SimpleUploadedFile(
                    "gallery.png",
                    b"\x89PNG\r\n\x1a\n",
                    content_type="image/png",
                ),
            )
            response = self.client.get(reverse("home"))

        self.assertContains(response, "Open Draft Portfolio image gallery")
        self.assertContains(response, '<span class="project-status project-status-draft">Draft</span>')
        self.assertContains(response, 'id="project-gallery-')
        self.assertContains(response, 'class="project-gallery-dialog"')
        self.assertContains(response, 'class="project-gallery-viewer"')
        self.assertContains(response, 'data-gallery-main-image')
        self.assertContains(response, 'data-gallery-thumbnail')
        self.assertContains(response, 'data-gallery-zoom')
        self.assertContains(response, "/media/projects/galleries/gallery.png")

    def test_homepage_lists_live_projects_before_drafts(self):
        Project.objects.create(
            title="Draft Project",
            category="Demo",
            status="draft",
            preview_style="p4",
            order=0,
        )
        Project.objects.create(
            title="Live Project",
            category="Demo",
            status="live",
            preview_style="p4",
            project_url="https://example.com/live",
            order=10,
        )

        response = self.client.get(reverse("home"))
        live_position = response.content.index(b"Live Project")
        draft_position = response.content.index(b"Draft Project")

        self.assertLess(live_position, draft_position)
        self.assertContains(response, '<span class="project-status project-status-live">Live</span>')
        self.assertContains(response, '<span class="project-status project-status-draft">Draft</span>')

    def test_project_preview_media_can_be_uploaded_and_rendered(self):
        user = get_user_model().objects.create_superuser(
            username="media-admin",
            email="media-admin@example.com",
            password="test-password",
        )
        self.client.force_login(user)

        with TemporaryDirectory() as media_root, override_settings(MEDIA_ROOT=media_root):
            uploads = [
                ("Animated GIF Project", "preview.gif", b"GIF89a", "image/gif", 0),
                ("Video Project", "preview.mp4", b"video", "video/mp4", 1),
            ]
            for title, filename, content, content_type, order in uploads:
                response = self.client.post(
                    reverse("admin:portfolio_project_add"),
                    {
                        "title": title,
                        "category": "Demo",
                        "summary": "",
                        "technologies": "",
                        "project_url": "",
                        "status": "draft",
                        "preview_media": SimpleUploadedFile(
                            filename,
                            content,
                            content_type=content_type,
                        ),
                        "preview_style": "p4",
                        "order": order,
                        "gallery_images-TOTAL_FORMS": "0",
                        "gallery_images-INITIAL_FORMS": "0",
                        "gallery_images-MIN_NUM_FORMS": "0",
                        "gallery_images-MAX_NUM_FORMS": "1000",
                        "_save": "Save",
                    },
                )
                self.assertEqual(response.status_code, 302)

            response = self.client.get(reverse("home"))
            self.assertContains(response, 'class="project-preview p4 has-media"')
            self.assertContains(response, 'src="/media/projects/previews/preview.gif"')
            self.assertContains(response, 'src="/media/projects/previews/preview.mp4"')
            self.assertContains(response, "<video", html=False)

    def test_contact_form_saves_message_and_redirects(self):
        response = self.client.post(
            reverse("home"),
            {
                "name": "Test Visitor",
                "email": "visitor@example.com",
                "subject": "Portfolio enquiry",
                "message": "I would like to discuss a project.",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.redirect_chain, [(reverse("home"), 302)])
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.get().email, "visitor@example.com")
        self.assertContains(response, "message has been received")

    def test_invalid_contact_form_is_not_saved(self):
        response = self.client.post(
            reverse("home"),
            {
                "name": "A",
                "email": "not-an-email",
                "subject": "x",
                "message": "short",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please enter a name")
        self.assertEqual(ContactMessage.objects.count(), 0)
