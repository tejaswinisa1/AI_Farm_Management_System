# Generated manually for Issue #5 — Add Confidence Score to AI Recommendations

import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('recommendations', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='croprecommendation',
            name='confidence_score',
            field=models.PositiveSmallIntegerField(
                default=0,
                help_text='Crop-suitability confidence as a percentage (0–100).',
                validators=[
                    django.core.validators.MinValueValidator(0),
                    django.core.validators.MaxValueValidator(100),
                ],
            ),
        ),
        migrations.AddField(
            model_name='fertilizerrecommendation',
            name='confidence_score',
            field=models.PositiveSmallIntegerField(
                default=0,
                help_text='Nutrient-match confidence as a percentage (0–100).',
                validators=[
                    django.core.validators.MinValueValidator(0),
                    django.core.validators.MaxValueValidator(100),
                ],
            ),
        ),
    ]
