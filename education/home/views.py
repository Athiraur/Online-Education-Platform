from django.shortcuts import render,redirect,get_object_or_404
from django.db import connection
from.forms import StudentRegistrationForm,StudenteditRegistrationForm,StafForm,StafeditForm
from.models import StudReg,StafReg
from django.contrib import messages

# Create your views here.
def front(request):
    return render(request,'front.html')

def admi_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM reg WHERE username=%s AND password=%s", [username, password])
            user = cursor.fetchone()

        if user:
            request.session['username'] = user[1]
            return redirect('admi_dash')
        else:
            return render(request, 'admin_login.html', {'error': 'Invalid login'})

    return render(request, 'admin_login.html')


def admi_dash(request):
    return render(request,'admi_dash.html')


def student_registration(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            student = form.save(commit=False)
            student.save()
            messages.success(request, 'Student registered successfully!')
            return redirect('student_registration')
        else:
            print(form.errors)  # ✅ Debugging
            messages.error(request, 'Please correct the errors below.')
    else:
        last_student = StudReg.objects.order_by('roll_no').last()
        if last_student:
            last_id = last_student.roll_no
            numeric_part = int(last_id[4:])  # Assumes 'STD' prefix
            new_student_id = f"Umsa{numeric_part + 1:03}"  # Format with leading zeros
        else:
            new_student_id = "Umsa123901"

        form = StudentRegistrationForm(initial={'roll_no': new_student_id})

    return render(request, 'stud_registration.html', {'form': form})


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import StudReg
from .forms import StudenteditRegistrationForm

def edit_student(request, roll_no):
    student = get_object_or_404(StudReg, roll_no=roll_no)

    if request.method == 'POST':
        form = StudenteditRegistrationForm(request.POST, request.FILES, instance=student)

        if form.is_valid():
            updated_student = form.save(commit=False)  

            # Keep existing image if no new image is uploaded
            if 'image' not in request.FILES:
                updated_student.image = student.image  

            updated_student.save()  
            messages.success(request, 'Student information updated successfully!')
            return redirect('edit_student', roll_no=roll_no)  
        else:
            print(form.errors)  
            messages.error(request, 'Please correct the errors below.')

    else:
        form = StudenteditRegistrationForm(instance=student)

    return render(request, 'edit_student.html', {'form': form, 'student': student})


def delete_student(request, roll_no):
    student = get_object_or_404(StudReg, roll_no=roll_no)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student successfully deleted!')
        return redirect('student_list')  

    messages.error(request, 'Invalid request method.')
    return redirect('student_list')


def student_list(request):
    students = StudReg.objects.all().order_by('-roll_no')  # Show latest students first
    return render(request, 'student_list.html', {'students': students})


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import StudReg

def student_login(request):
    if request.method == 'POST':
        roll_no = request.POST['roll_no']
        password = request.POST['password']

        try:
            # Fetch the student record based on the roll_no
            student = StudReg.objects.get(roll_no=roll_no)

            # Check if the entered password matches the stored password
            if student.password == password:
                request.session['roll_no'] = student.roll_no  # Store roll_no in session
                return redirect('student_profile', roll_no=roll_no)  # Redirect to student profile
            else:
                messages.error(request, 'Invalid password')

        except StudReg.DoesNotExist:
            messages.error(request, 'Invalid Roll Number')

    return render(request, 'student_login.html')


def student_profile(request, roll_no):
    # Retrieve the student object based on roll_no
    student = get_object_or_404(StudReg, roll_no=roll_no)
    
    # Pass the student object to the template
    return render(request, 'student_profile.html', {'student': student})

def staf_registration(request):
    if request.method == 'POST':
        form = StafForm(request.POST, request.FILES)
        if form.is_valid():
            staf = form.save(commit=False)
            staf.save()
            messages.success(request, 'Staff registered successfully!')
            return redirect('staf_registration')
        else:
            print(form.errors)  # ✅ Debugging form errors
            messages.error(request, 'Please correct the errors below.')
    else:
        last_staf = StafReg.objects.order_by('staf_id').last()
        if last_staf:
            last_id = last_staf.staf_id
            numeric_part = int(last_id[3:])  # Assumes 'STF' prefix
            new_staf_id = f"STF{numeric_part + 1:03}"  # Format with leading zeros
        else:
            new_staf_id = "STF001"  # ✅ Corrected missing zero padding

        form = StafForm(initial={'staf_id': new_staf_id})

    return render(request, 'staf_registration.html', {'form': form})

def edit_staf(request, staf_id):
    staf = get_object_or_404(StafReg, staf_id=staf_id)  # Ensure staf_id is valid

    if request.method == 'POST':
        form = StafeditForm(request.POST, request.FILES, instance=staf)

        if form.is_valid():
            form.save()
            messages.success(request, 'Staff information updated successfully!')
            return redirect('staf_list')  # Redirect to staff list after update
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StafeditForm(instance=staf)

    return render(request, 'edit_staf.html', {'form': form, 'staf': staf})


def delete_staf(request, staf_id):
    staf = get_object_or_404(StafReg, staf_id=staf_id)

    if request.method == 'POST':
        staf.delete()
        messages.success(request, 'Staff successfully deleted!')
        return redirect('staf_list')  

    messages.error(request, 'Invalid request method.')
    return redirect('staf_list')


def staf_list(request):
    staf = StafReg.objects.all().order_by('-staf_id')  # Show latest students first
    return render(request, 'staf_list.html', {'staf': staf})



def staf_login(request):
    if request.method == 'POST':
        staf_id = request.POST['staf_id']
        password = request.POST['password']

        try:
            # Fetch the student record based on the roll_no
            staf = StafReg.objects.get(staf_id=staf_id)

            # Check if the entered password matches the stored password
            if staf.password == password:
                request.session['staf_id'] = staf.staf_id  # Store roll_no in session
                return redirect('staf_profile', staf_id=staf_id)  # Redirect to student profile
            else:
                messages.error(request, 'Invalid password')

        except StafReg.DoesNotExist:
            messages.error(request, 'Invalid staf id Number')

    return render(request, 'staf_login.html')


def staf_profile(request, staf_id):
    # Retrieve the student object based on roll_no
    staf = get_object_or_404(StafReg, staf_id=staf_id)
    
    # Pass the student object to the template
    return render(request, 'staf_profile.html', {'staf': staf})

def books(request):
    return render(request,'books.html')

def about(request):
    return render(request,'about.html')


def result(request):
    return render(request,'result.html')

def syllabus(request):
    return render(request,'syllabus.html')

def timetable(request):
    return render(request,'timetable.html')

def assignment(request):
    return render(request,'assignment.html')