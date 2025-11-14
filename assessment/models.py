from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Question(models.Model):
    """Model to store mental health assessment questions"""
    text = models.TextField(help_text="The question text")
    category = models.CharField(
        max_length=100,
        choices=[
            ('anxiety', 'Anxiety'),
            ('depression', 'Depression'),
            ('stress', 'Stress'),
            ('self_esteem', 'Self-Esteem'),
            ('social', 'Social Support'),
        ],
        help_text="Category of the question"
    )
    order = models.IntegerField(default=0, help_text="Display order")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', 'id']
    
    def __str__(self):
        return f"{self.category}: {self.text[:50]}..."


class AssessmentResponse(models.Model):
    """Model to store individual responses to questions"""
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='responses')
    score = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Response score from 1 (Never/Rarely) to 5 (Always/Very Often)"
    )
    session_id = models.CharField(max_length=100, help_text="Session identifier")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"{self.question.category}: Score {self.score}"


class AssessmentResult(models.Model):
    """Model to store overall assessment results and guidance"""
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('moderate', 'Moderate'),
        ('high', 'High'),
        ('severe', 'Severe'),
    ]
    
    session_id = models.CharField(max_length=100, unique=True, help_text="Unique session identifier")
    overall_score = models.FloatField(help_text="Overall assessment score")
    anxiety_score = models.FloatField(default=0)
    depression_score = models.FloatField(default=0)
    stress_score = models.FloatField(default=0)
    self_esteem_score = models.FloatField(default=0)
    social_score = models.FloatField(default=0)
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)
    guidance = models.TextField(help_text="Personalized guidance based on results")
    recommendations = models.TextField(help_text="Recommended actions and resources")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Session {self.session_id}: {self.severity} ({self.overall_score})"


class SupportResource(models.Model):
    """Model to store support resources and guidance information"""
    RESOURCE_TYPES = [
        ('crisis', 'Crisis Support'),
        ('professional', 'Professional Help'),
        ('self_help', 'Self-Help Resources'),
        ('online', 'Online Resources'),
        ('app', 'Mobile Apps'),
        ('support_group', 'Support Groups'),
        ('educational', 'Educational Materials'),
    ]
    
    title = models.CharField(max_length=200, help_text="Resource title")
    description = models.TextField(help_text="Description of the resource")
    resource_type = models.CharField(max_length=50, choices=RESOURCE_TYPES)
    url = models.URLField(blank=True, null=True, help_text="Website URL (if applicable)")
    phone = models.CharField(max_length=50, blank=True, help_text="Phone number (if applicable)")
    text_number = models.CharField(max_length=50, blank=True, help_text="Text/SMS number (if applicable)")
    available_24_7 = models.BooleanField(default=False, help_text="Available 24/7")
    applicable_categories = models.CharField(
        max_length=200,
        blank=True,
        help_text="Comma-separated list of applicable categories (anxiety, depression, stress, etc.)"
    )
    priority = models.IntegerField(
        default=0,
        help_text="Display priority (higher numbers appear first)"
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-priority', 'title']
    
    def __str__(self):
        return self.title
    
    def get_applicable_categories_list(self):
        """Return list of applicable categories"""
        if self.applicable_categories:
            return [cat.strip() for cat in self.applicable_categories.split(',')]
        return []
