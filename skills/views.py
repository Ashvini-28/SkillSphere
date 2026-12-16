
from django.shortcuts import render
from .models import Skill


def dashboard(request):

    total_skills = Skill.objects.count()

    learning_skills = Skill.objects.filter(
        status='Learning'
    ).count()

    completed_skills = Skill.objects.filter(
        status='Completed'
    ).count()

    context = {
        'total_skills': total_skills,
        'learning_skills': learning_skills,
        'completed_skills': completed_skills,
    }

    return render(
        request,
        'skills/dashboard.html',
        context
    )
