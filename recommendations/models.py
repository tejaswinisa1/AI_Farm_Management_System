from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from farmers.models import Land
from crops.models import Crop


class FertilizerRecommendation(models.Model):
    land = models.ForeignKey(Land, on_delete=models.CASCADE)
    crop = models.ForeignKey(Crop, on_delete=models.CASCADE)
    date_recommended = models.DateField(auto_now_add=True)
    nitrogen_recommended = models.DecimalField(max_digits=5, decimal_places=2)
    phosphorus_recommended = models.DecimalField(max_digits=5, decimal_places=2)
    potassium_recommended = models.DecimalField(max_digits=5, decimal_places=2)
    notes = models.TextField(blank=True)
    # Confidence score: 0–100 integer percentage.
    # Represents how well the current soil nutrient levels match this crop's
    # requirements. Stored so it can be displayed in saved-recommendation views
    # without re-running the scoring engine.
    confidence_score = models.PositiveSmallIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Nutrient-match confidence as a percentage (0–100).",
    )

    def __str__(self):
        return f"Recommendation for {self.land.name} - {self.crop.name}"

    @property
    def confidence_label(self):
        """Human-readable label derived from the stored confidence score."""
        if self.confidence_score >= 75:
            return "High"
        if self.confidence_score >= 50:
            return "Medium"
        return "Low"

    @property
    def confidence_color(self):
        """Bootstrap colour token for the confidence badge."""
        if self.confidence_score >= 75:
            return "success"
        if self.confidence_score >= 50:
            return "warning"
        return "danger"


class CropRecommendation(models.Model):
    land = models.ForeignKey(Land, on_delete=models.CASCADE)
    recommended_crop = models.ForeignKey(Crop, on_delete=models.CASCADE)
    date_recommended = models.DateField(auto_now_add=True)
    reason = models.TextField()
    # Confidence score: 0–100 integer percentage derived from the rule-based
    # scoring engine (score 0–10 → calibrated percentage via sigmoid mapping).
    confidence_score = models.PositiveSmallIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Crop-suitability confidence as a percentage (0–100).",
    )

    def __str__(self):
        return f"Crop recommendation for {self.land.name}"

    @property
    def confidence_label(self):
        if self.confidence_score >= 75:
            return "High"
        if self.confidence_score >= 50:
            return "Medium"
        return "Low"

    @property
    def confidence_color(self):
        if self.confidence_score >= 75:
            return "success"
        if self.confidence_score >= 50:
            return "warning"
        return "danger"
