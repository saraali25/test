from django.shortcuts import render, redirect
from django.contrib.auth.decorators import user_passes_test
from Users.models import Profile
from courses.models import Course, Video

def is_admin(user):
    return user.is_staff

@user_passes_test(is_admin)
def upload_video(request):
    if request.method == 'POST':
        course_id = request.POST['course']
        title = request.POST['title']
        file = request.FILES['video']
        course = Course.objects.get(id=course_id)
        Video.objects.create(course=course, title=title, video_file=file)
        return redirect('dashboard')
    courses = Course.objects.all()
    return render(request, 'dashboard/upload_video.html', {'courses': courses})

@user_passes_test(is_admin)
def enroll_user(request):
    if request.method == 'POST':
        user_id = request.POST['user']
        course_ids = request.POST.getlist('courses')
        profile = Profile.objects.get(user_id=user_id)
        profile.courses.set(course_ids)
        '''The .set() method takes an iterable of model instances or primary key values 
        as its objs argument. 
        It then updates the Many-to-Many relationship in the database 
        to reflect this new set of related objects.
        ////example
        profile.courses.set([1, 2, 3])  # Using primary key values
         profile.courses.set([course1, course2, course3])  # Using model instances
        '''
        
        return redirect('dashboard')
    users = Profile.objects.all()
    courses = Course.objects.all()
    return render(request, 'dashboard/enroll_user.html', {'users': users, 'courses': courses})
