from django.core.management.base import BaseCommand
from assessment.models import Question


class Command(BaseCommand):
    help = 'Loads initial assessment questions into the database'

    def handle(self, *args, **options):
        questions_data = [
            # Anxiety Questions
            {'text': 'I feel worried or anxious about various things.', 'category': 'anxiety', 'order': 1},
            {'text': 'I have difficulty controlling my worries.', 'category': 'anxiety', 'order': 2},
            {'text': 'I feel restless or on edge.', 'category': 'anxiety', 'order': 3},
            {'text': 'I have trouble relaxing.', 'category': 'anxiety', 'order': 4},
            {'text': 'I experience physical symptoms of anxiety (e.g., rapid heartbeat, sweating, trembling).', 'category': 'anxiety', 'order': 5},
            
            # Depression Questions
            {'text': 'I feel sad, down, or hopeless.', 'category': 'depression', 'order': 6},
            {'text': 'I have lost interest or pleasure in activities I used to enjoy.', 'category': 'depression', 'order': 7},
            {'text': 'I feel tired or have low energy.', 'category': 'depression', 'order': 8},
            {'text': 'I have difficulty concentrating or making decisions.', 'category': 'depression', 'order': 9},
            {'text': 'I have thoughts of hurting myself or ending my life.', 'category': 'depression', 'order': 10},
            
            # Stress Questions
            {'text': 'I feel overwhelmed by my responsibilities.', 'category': 'stress', 'order': 11},
            {'text': 'I have trouble sleeping due to stress.', 'category': 'stress', 'order': 12},
            {'text': 'I feel irritable or easily frustrated.', 'category': 'stress', 'order': 13},
            {'text': 'I have difficulty managing my daily tasks.', 'category': 'stress', 'order': 14},
            {'text': 'I feel like I have too much on my plate.', 'category': 'stress', 'order': 15},
            
            # Self-Esteem Questions
            {'text': 'I feel good about myself.', 'category': 'self_esteem', 'order': 16},
            {'text': 'I am confident in my abilities.', 'category': 'self_esteem', 'order': 17},
            {'text': 'I feel that I am a person of worth.', 'category': 'self_esteem', 'order': 18},
            {'text': 'I am satisfied with who I am.', 'category': 'self_esteem', 'order': 19},
            {'text': 'I feel positive about my future.', 'category': 'self_esteem', 'order': 20},
            
            # Social Support Questions
            {'text': 'I have people I can turn to for support when I need it.', 'category': 'social', 'order': 21},
            {'text': 'I feel connected to others in my life.', 'category': 'social', 'order': 22},
            {'text': 'I feel lonely or isolated.', 'category': 'social', 'order': 23},
            {'text': 'I have meaningful relationships with others.', 'category': 'social', 'order': 24},
            {'text': 'I feel that people care about me.', 'category': 'social', 'order': 25},
        ]
        
        created_count = 0
        skipped_count = 0
        
        for q_data in questions_data:
            question, created = Question.objects.get_or_create(
                text=q_data['text'],
                defaults={
                    'category': q_data['category'],
                    'order': q_data['order']
                }
            )
            if created:
                created_count += 1
            else:
                skipped_count += 1
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully loaded questions: {created_count} created, {skipped_count} already exist.'
            )
        )

