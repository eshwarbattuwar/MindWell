from django.core.management.base import BaseCommand
from assessment.models import SupportResource


class Command(BaseCommand):
    help = 'Loads initial support resources into the database'

    def handle(self, *args, **options):
        resources_data = [
            # Crisis Support (High Priority)
            {
                'title': '988 Suicide & Crisis Lifeline',
                'description': 'Free, confidential support for people in distress, prevention and crisis resources. Available 24/7.',
                'resource_type': 'crisis',
                'phone': '988',
                'available_24_7': True,
                'priority': 100,
                'applicable_categories': 'anxiety,depression,stress'
            },
            {
                'title': 'Crisis Text Line',
                'description': 'Free 24/7 crisis support via text message. Text HOME to get started.',
                'resource_type': 'crisis',
                'text_number': '741741',
                'available_24_7': True,
                'priority': 99,
                'applicable_categories': 'anxiety,depression,stress'
            },
            {
                'title': 'National Domestic Violence Hotline',
                'description': '24/7 support for victims and survivors of domestic violence.',
                'resource_type': 'crisis',
                'phone': '1-800-799-7233',
                'url': 'https://www.thehotline.org',
                'available_24_7': True,
                'priority': 98,
                'applicable_categories': 'stress,anxiety'
            },
            
            # Professional Help
            {
                'title': 'Psychology Today Therapist Directory',
                'description': 'Find licensed therapists, counselors, and psychiatrists in your area.',
                'resource_type': 'professional',
                'url': 'https://www.psychologytoday.com',
                'priority': 90,
                'applicable_categories': 'anxiety,depression,stress,self_esteem,social'
            },
            {
                'title': 'SAMHSA Treatment Locator',
                'description': 'Find mental health and substance abuse treatment facilities near you.',
                'resource_type': 'professional',
                'phone': '1-800-662-4357',
                'url': 'https://www.samhsa.gov/find-treatment',
                'priority': 89,
                'applicable_categories': 'anxiety,depression,stress'
            },
            {
                'title': 'GoodTherapy',
                'description': 'Directory of therapists and mental health professionals. Learn about different therapy approaches.',
                'resource_type': 'professional',
                'url': 'https://www.goodtherapy.org',
                'priority': 88,
                'applicable_categories': 'anxiety,depression,stress,self_esteem,social'
            },
            
            # Online Resources
            {
                'title': 'Mental Health America',
                'description': 'Resources, screening tools, and information about mental health conditions.',
                'resource_type': 'online',
                'url': 'https://www.mhanational.org',
                'priority': 85,
                'applicable_categories': 'anxiety,depression,stress,self_esteem'
            },
            {
                'title': 'National Alliance on Mental Illness (NAMI)',
                'description': 'Education, advocacy, and support for individuals and families affected by mental illness.',
                'resource_type': 'online',
                'phone': '1-800-950-6264',
                'url': 'https://www.nami.org',
                'priority': 84,
                'applicable_categories': 'anxiety,depression,stress,social'
            },
            {
                'title': 'Anxiety and Depression Association of America',
                'description': 'Resources, information, and support for anxiety and depression.',
                'resource_type': 'online',
                'url': 'https://adaa.org',
                'priority': 83,
                'applicable_categories': 'anxiety,depression'
            },
            
            # Mobile Apps
            {
                'title': 'Headspace',
                'description': 'Meditation and mindfulness app with guided sessions for stress, anxiety, and sleep.',
                'resource_type': 'app',
                'url': 'https://www.headspace.com',
                'priority': 80,
                'applicable_categories': 'anxiety,stress'
            },
            {
                'title': 'Calm',
                'description': 'Meditation, sleep stories, and relaxation exercises for mental wellness.',
                'resource_type': 'app',
                'url': 'https://www.calm.com',
                'priority': 79,
                'applicable_categories': 'anxiety,stress'
            },
            {
                'title': 'Talkspace',
                'description': 'Online therapy platform connecting you with licensed therapists via text, video, or voice.',
                'resource_type': 'app',
                'url': 'https://www.talkspace.com',
                'priority': 78,
                'applicable_categories': 'anxiety,depression,stress'
            },
            {
                'title': 'BetterHelp',
                'description': 'Online counseling platform providing affordable, accessible mental health services.',
                'resource_type': 'app',
                'url': 'https://www.betterhelp.com',
                'priority': 77,
                'applicable_categories': 'anxiety,depression,stress,self_esteem,social'
            },
            
            # Self-Help Resources
            {
                'title': 'Mental Health First Aid',
                'description': 'Training programs to help identify, understand, and respond to signs of mental health challenges.',
                'resource_type': 'self_help',
                'url': 'https://www.mentalhealthfirstaid.org',
                'priority': 75,
                'applicable_categories': 'anxiety,depression,stress'
            },
            {
                'title': 'Mindfulness-Based Stress Reduction (MBSR)',
                'description': 'Programs and resources for learning mindfulness practices to reduce stress and improve well-being.',
                'resource_type': 'self_help',
                'url': 'https://www.umassmed.edu/cfm/',
                'priority': 74,
                'applicable_categories': 'stress,anxiety'
            },
            
            # Support Groups
            {
                'title': 'NAMI Support Groups',
                'description': 'Peer-led support groups for individuals and families affected by mental illness.',
                'resource_type': 'support_group',
                'url': 'https://www.nami.org/Support-Education/Support-Groups',
                'priority': 70,
                'applicable_categories': 'depression,anxiety,stress,social'
            },
            {
                'title': 'Depression and Bipolar Support Alliance',
                'description': 'Support groups and resources for people with depression and bipolar disorder.',
                'resource_type': 'support_group',
                'url': 'https://www.dbsalliance.org',
                'priority': 69,
                'applicable_categories': 'depression'
            },
            {
                'title': 'Anxiety Anonymous',
                'description': 'Support groups for people dealing with anxiety and related disorders.',
                'resource_type': 'support_group',
                'url': 'https://www.anxietyanonymous.org',
                'priority': 68,
                'applicable_categories': 'anxiety'
            },
            
            # Educational Materials
            {
                'title': 'CDC Mental Health Resources',
                'description': 'Comprehensive information about mental health, coping strategies, and getting help.',
                'resource_type': 'educational',
                'url': 'https://www.cdc.gov/mentalhealth',
                'priority': 60,
                'applicable_categories': 'anxiety,depression,stress,self_esteem'
            },
            {
                'title': 'National Institute of Mental Health (NIMH)',
                'description': 'Research-based information about mental health disorders and treatments.',
                'resource_type': 'educational',
                'url': 'https://www.nimh.nih.gov',
                'priority': 59,
                'applicable_categories': 'anxiety,depression,stress'
            },
        ]
        
        created_count = 0
        skipped_count = 0
        
        for resource_data in resources_data:
            resource, created = SupportResource.objects.get_or_create(
                title=resource_data['title'],
                defaults={
                    'description': resource_data['description'],
                    'resource_type': resource_data['resource_type'],
                    'phone': resource_data.get('phone', ''),
                    'text_number': resource_data.get('text_number', ''),
                    'url': resource_data.get('url', ''),
                    'available_24_7': resource_data.get('available_24_7', False),
                    'priority': resource_data.get('priority', 0),
                    'applicable_categories': resource_data.get('applicable_categories', ''),
                    'is_active': True
                }
            )
            if created:
                created_count += 1
            else:
                skipped_count += 1
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully loaded support resources: {created_count} created, {skipped_count} already exist.'
            )
        )

