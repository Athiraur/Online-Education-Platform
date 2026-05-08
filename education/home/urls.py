
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from.import views

urlpatterns = [
    path('', views.front,name='front'),
    path('admi-login/', views.admi_login,name='admi_login'),
    path('admi-dash/', views.admi_dash,name='admi_dash'),
    path('student-registartion/', views.student_registration,name='student_registration'),

    path('edit/<str:roll_no>/', views.edit_student, name='edit_student'),
    path('delete/<str:roll_no>/', views.delete_student, name='delete_student'),
    path('list/', views.student_list, name='student_list'),
    path('login/', views.student_login, name='student_login'),
    path('profile/<str:roll_no>/', views.student_profile, name='student_profile'),
    path('staf-registartion/', views.staf_registration,name='staf_registration'),
    
   path('staf/edit/<str:staf_id>/', views.edit_staf, name='edit_staf'),
   path('staf/delete/<str:staf_id>/', views.delete_staf, name='delete_staf'),
   path('staf/list/', views.staf_list, name='staf_list'), 
   
    path('staf/login/', views.staf_login, name='staf_login'),
    path('staf/profile/<str:staf_id>/', views.staf_profile, name='staf_profile'),
    path('books/',views.books,name='books'),
    path('about/',views.about,name='about'),
    path('result/',views.result,name='result'),
    path('syllabus/',views.syllabus,name='syllabus'),
    path('timetable/',views.timetable,name='timetable'),
    path('assignment/',views.assignment,name='assignment')

]



if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


