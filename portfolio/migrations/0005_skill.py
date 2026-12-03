from django.db import migrations, models


def create_default_skills(apps, schema_editor):
    Skill = apps.get_model("portfolio", "Skill")
    skills = [
        ("Shopify", "S"),
        ("Liquid", "{%}"),
        ("HTML5", "<>"),
        ("CSS3", "#"),
        ("JavaScript", "JS"),
        ("Python", "Py"),
        ("Django", "Dj"),
        ("Klaviyo", "K"),
        ("Git", "⌘"),
        ("GitHub", "GH"),
        ("REST APIs", "↔"),
    ]
    Skill.objects.using(schema_editor.connection.alias).bulk_create(
        Skill(name=name, icon=icon, order=order)
        for order, (name, icon) in enumerate(skills)
    )


class Migration(migrations.Migration):

    dependencies = [
        ("portfolio", "0004_project_status_projectgalleryimage"),
    ]

    operations = [
        migrations.CreateModel(
            name="Skill",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("name", models.CharField(max_length=80)),
                (
                    "icon",
                    models.CharField(
                        help_text="Enter a short icon, emoji, or text mark to display on the card.",
                        max_length=30,
                    ),
                ),
                ("order", models.PositiveIntegerField(default=0)),
            ],
            options={
                "verbose_name": "skill card",
                "verbose_name_plural": "skill cards",
                "ordering": ["order", "id"],
            },
        ),
        migrations.RunPython(create_default_skills, migrations.RunPython.noop),
    ]
