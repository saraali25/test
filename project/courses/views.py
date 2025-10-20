from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Course
# Create your views here.
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

@login_required
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if not request.user.is_staff and course not in request.user.profile.courses.all():
        return render(request, 'courses/access_denied.html')
    return render(request, 'courses/course_detail.html', {'course': course})
