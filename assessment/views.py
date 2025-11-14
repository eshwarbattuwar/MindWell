from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, ProfileForm
import uuid
from .models import Question, AssessmentResponse, AssessmentResult, SupportResource


def home(request):
    """Home page with introduction to the assessment"""
    return render(request, 'assessment/home.html')


def assessment(request):
    """Display the assessment questions"""
    questions = Question.objects.all()
    if not questions.exists():
        # If no questions exist, show a message
        return render(request, 'assessment/assessment.html', {
            'questions': [],
            'no_questions': True
        })
    return render(request, 'assessment/assessment.html', {
        'questions': questions,
        'no_questions': False
    })


def submit_assessment(request):
    """Process assessment submission and generate results"""
    if request.method == 'POST':
        session_id = str(uuid.uuid4())
        responses_data = {}
        # Optional free-text sentiment input
        free_text = request.POST.get('sentiment_text', '')
        
        # Process all submitted responses
        for key, value in request.POST.items():
            if key.startswith('question_'):
                question_id = int(key.replace('question_', ''))
                try:
                    score = int(value)
                    if 1 <= score <= 5:
                        question = Question.objects.get(id=question_id)
                        AssessmentResponse.objects.create(
                            question=question,
                            score=score,
                            session_id=session_id
                        )
                        category = question.category
                        if category not in responses_data:
                            responses_data[category] = []
                        responses_data[category].append(score)
                except (ValueError, Question.DoesNotExist):
                    continue
        
        # Calculate category scores
        category_scores = {}
        for category, scores in responses_data.items():
            category_scores[category] = sum(scores) / len(scores) if scores else 0
        
        # Calculate overall score (average of all category scores)
        overall_score = sum(category_scores.values()) / len(category_scores) if category_scores else 0
        
        # Determine severity
        if overall_score >= 4.0:
            severity = 'severe'
        elif overall_score >= 3.0:
            severity = 'high'
        elif overall_score >= 2.0:
            severity = 'moderate'
        else:
            severity = 'low'
        
        # Generate guidance and recommendations
        guidance, recommendations = generate_guidance(category_scores, severity, overall_score)
        
        # Create assessment result
        result = AssessmentResult.objects.create(
            session_id=session_id,
            overall_score=overall_score,
            anxiety_score=category_scores.get('anxiety', 0),
            depression_score=category_scores.get('depression', 0),
            stress_score=category_scores.get('stress', 0),
            self_esteem_score=category_scores.get('self_esteem', 0),
            social_score=category_scores.get('social', 0),
            severity=severity,
            guidance=guidance,
            recommendations=recommendations
        )

        # Simple sentiment analysis (very lightweight heuristic)
        if free_text:
            sentiment = analyze_sentiment_simple(free_text)
            # Store in session for display on next page without persisting PII
            request.session['sentiment_info'] = {
                'label': sentiment['label'],
                'score': sentiment['score'],
                'excerpt': (free_text[:200] + ('…' if len(free_text) > 200 else ''))
            }

        return redirect('assessment:results', session_id=session_id)
    
    return redirect('assessment:assessment')


def results(request, session_id):
    """Display assessment results"""
    try:
        result = AssessmentResult.objects.get(session_id=session_id)
        responses = AssessmentResponse.objects.filter(session_id=session_id).select_related('question')
        
        # Get relevant support resources based on high-scoring categories
        high_categories = []
        if result.anxiety_score >= 3.0:
            high_categories.append('anxiety')
        if result.depression_score >= 3.0:
            high_categories.append('depression')
        if result.stress_score >= 3.0:
            high_categories.append('stress')
        if result.self_esteem_score >= 3.0:
            high_categories.append('self_esteem')
        if result.social_score >= 3.0:
            high_categories.append('social')
        
        # Get support resources - crisis first, then relevant ones
        crisis_resources = SupportResource.objects.filter(
            resource_type='crisis',
            is_active=True
        ).order_by('-priority')
        
        relevant_resources = []
        if high_categories:
            for resource in SupportResource.objects.filter(is_active=True).exclude(resource_type='crisis'):
                applicable = resource.get_applicable_categories_list()
                if not applicable or any(cat in applicable for cat in high_categories):
                    relevant_resources.append(resource)
        
        # Combine: crisis first, then relevant, then general
        all_support_resources = list(crisis_resources) + relevant_resources[:10]  # Limit to 10 additional
        
        # Pull transient sentiment (if provided) and then clear
        sentiment_info = request.session.pop('sentiment_info', None)

        return render(request, 'assessment/results.html', {
            'result': result,
            'responses': responses,
            'support_resources': all_support_resources,
            'high_categories': high_categories,
            'sentiment_info': sentiment_info
        })
    except AssessmentResult.DoesNotExist:
        return render(request, 'assessment/results.html', {
            'error': 'Results not found'
        })


def support_resources(request):
    """Display all support resources"""
    category_filter = request.GET.get('category', '')
    
    resources = SupportResource.objects.filter(is_active=True)
    
    # Group by resource type
    resources_by_type = {}
    for resource_type, display_name in SupportResource.RESOURCE_TYPES:
        type_resources = resources.filter(resource_type=resource_type)
        if category_filter:
            type_resources = [
                r for r in type_resources 
                if not r.applicable_categories or category_filter in r.get_applicable_categories_list()
            ]
        if type_resources:
            resources_by_type[display_name] = list(type_resources)
    
    # Get crisis resources prominently
    crisis_resources = list(resources.filter(resource_type='crisis', is_active=True).order_by('-priority'))
    
    return render(request, 'assessment/support.html', {
        'resources_by_type': resources_by_type,
        'crisis_resources': crisis_resources,
        'selected_category': category_filter
    })


def privacy(request):
    """Privacy and data handling page"""
    return render(request, 'assessment/privacy.html')


def download_report(request, session_id):
    """Provide a downloadable HTML report for the given session"""
    try:
        result = AssessmentResult.objects.get(session_id=session_id)
        lines = []
        lines.append('<!DOCTYPE html><html><head><meta charset="utf-8"><title>Assessment Report</title></head><body>')
        lines.append(f'<h1>Assessment Report</h1>')
        lines.append(f'<p><strong>Session:</strong> {result.session_id}</p>')
        lines.append(f'<p><strong>Overall Score:</strong> {result.overall_score:.2f} / 5.00</p>')
        lines.append(f'<p><strong>Severity:</strong> {result.get_severity_display()}</p>')
        lines.append('<h2>Category Scores</h2>')
        lines.append('<ul>')
        lines.append(f'<li>Anxiety: {result.anxiety_score:.2f}</li>')
        lines.append(f'<li>Depression: {result.depression_score:.2f}</li>')
        lines.append(f'<li>Stress: {result.stress_score:.2f}</li>')
        lines.append(f'<li>Self-Esteem: {result.self_esteem_score:.2f}</li>')
        lines.append(f'<li>Social Support: {result.social_score:.2f}</li>')
        lines.append('</ul>')
        lines.append('<h2>Guidance</h2>')
        lines.append(f'<p>{result.guidance}</p>')
        lines.append('<h2>Recommendations</h2>')
        lines.append(f'<pre style="white-space:pre-wrap;">{result.recommendations}</pre>')
        lines.append('<p style="margin-top:20px; font-size: 0.9em; color: #666;">This report is informational and not medical advice.</p>')
        lines.append('</body></html>')
        content = "".join(lines)
        response = HttpResponse(content, content_type='text/html')
        response['Content-Disposition'] = f'attachment; filename="assessment-report-{session_id}.html"'
        return response
    except AssessmentResult.DoesNotExist:
        return redirect('assessment:results', session_id=session_id)


def signup(request):
    """User signup using Django's built-in UserCreationForm"""
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Your account has been created and you are now logged in.')
            return redirect('assessment:home')
        else:
            # Surface validation errors to the user
            for field, errs in form.errors.items():
                for err in errs:
                    if field == '__all__':
                        messages.error(request, err)
                    else:
                        messages.error(request, f"{field}: {err}")
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})


@login_required
def profile(request):
    """Simple profile page showing basic user information"""
    return render(request, 'assessment/profile.html', {
        'user_obj': request.user,
    })


@login_required
def profile_edit(request):
    """Allow user to edit username and email"""
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('assessment:profile')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'assessment/profile_edit.html', {'form': form})


def generate_guidance(category_scores, severity, overall_score):
    """Generate personalized guidance based on assessment results"""
    
    guidance_parts = []
    recommendations = []
    
    # Overall guidance
    if severity == 'severe':
        guidance_parts.append(
            "Your assessment indicates that you may be experiencing significant mental health challenges. "
            "This is important, and seeking professional help is strongly recommended."
        )
        recommendations.append("Consult with a mental health professional as soon as possible")
        recommendations.append("Contact a crisis helpline if you're in immediate distress")
        recommendations.append("Reach out to trusted friends or family members for support")
    elif severity == 'high':
        guidance_parts.append(
            "Your assessment suggests you're dealing with notable mental health concerns. "
            "Professional support could be very beneficial for your well-being."
        )
        recommendations.append("Consider speaking with a mental health counselor or therapist")
        recommendations.append("Explore self-help resources and coping strategies")
        recommendations.append("Build a support network of trusted individuals")
    elif severity == 'moderate':
        guidance_parts.append(
            "You're experiencing some mental health challenges that are worth addressing. "
            "Taking proactive steps now can help prevent things from getting more difficult."
        )
        recommendations.append("Practice self-care and stress management techniques")
        recommendations.append("Consider speaking with a counselor or therapist")
        recommendations.append("Join support groups or community activities")
    else:
        guidance_parts.append(
            "Your assessment shows relatively low levels of concern, which is positive. "
            "However, it's still important to maintain good mental health practices."
        )
        recommendations.append("Continue practicing self-care and mindfulness")
        recommendations.append("Maintain healthy relationships and social connections")
        recommendations.append("Stay aware of your mental health and seek help if needed")
    
    # Category-specific guidance
    high_categories = [cat for cat, score in category_scores.items() if score >= 3.0]
    
    if 'anxiety' in high_categories:
        guidance_parts.append(
            "You're experiencing elevated anxiety levels. Consider practicing relaxation techniques "
            "such as deep breathing, meditation, or progressive muscle relaxation."
        )
        recommendations.append("Try mindfulness meditation apps (Headspace, Calm)")
        recommendations.append("Practice daily breathing exercises")
        recommendations.append("Consider cognitive-behavioral therapy (CBT) for anxiety")
    
    if 'depression' in high_categories:
        guidance_parts.append(
            "Your responses suggest you may be experiencing symptoms of depression. "
            "Remember that depression is treatable, and help is available."
        )
        recommendations.append("Reach out to a mental health professional specializing in depression")
        recommendations.append("Maintain regular sleep and exercise routines")
        recommendations.append("Engage in activities that bring you joy or purpose")
    
    if 'stress' in high_categories:
        guidance_parts.append(
            "Your stress levels appear to be high. Managing stress is crucial for your overall well-being."
        )
        recommendations.append("Practice time management and set realistic goals")
        recommendations.append("Engage in regular physical exercise")
        recommendations.append("Learn and practice stress-reduction techniques")
    
    if 'self_esteem' in high_categories:
        guidance_parts.append(
            "Your responses indicate concerns about self-esteem. Building self-confidence is a journey "
            "that can be supported with the right tools and help."
        )
        recommendations.append("Practice positive self-talk and affirmations")
        recommendations.append("Set and celebrate small, achievable goals")
        recommendations.append("Consider working with a therapist on self-esteem issues")
    
    if 'social' in high_categories:
        guidance_parts.append(
            "You may be feeling isolated or lacking in social support. Building connections is important "
            "for mental health."
        )
        recommendations.append("Join clubs, groups, or activities that interest you")
        recommendations.append("Reach out to reconnect with old friends")
        recommendations.append("Consider support groups for shared experiences")
    
    guidance = " ".join(guidance_parts)
    
    # Add general resources
    recommendations.append("National Suicide Prevention Lifeline: 988 (24/7 support)")
    recommendations.append("Crisis Text Line: Text HOME to 741741")
    recommendations.append("Talk to your primary care physician about mental health resources")
    
    recommendations_text = "\n• ".join(recommendations)
    recommendations_text = "• " + recommendations_text
    
    return guidance, recommendations_text


def analyze_sentiment_simple(text):
    """Very basic rule-based sentiment estimation.
    Returns dict with label in {positive, neutral, negative} and score 0..1.
    """
    text_l = text.lower()
    positive_words = {
        'good','okay','fine','hopeful','calm','better','improving','relieved','positive','content','happy','joy','grateful','strong'
    }
    negative_words = {
        'bad','sad','anxious','worried','depressed','hopeless','stressed','overwhelmed','angry','upset','terrible','awful','panic','lonely'
    }
    pos = sum(w in text_l for w in positive_words)
    neg = sum(w in text_l for w in negative_words)
    score = 0.5
    label = 'neutral'
    if pos > neg:
        label = 'positive'
        score = min(1.0, 0.5 + (pos - neg) * 0.1)
    elif neg > pos:
        label = 'negative'
        score = max(0.0, 0.5 - (neg - pos) * 0.1)
    return {'label': label, 'score': round(score, 2)}
