from django import forms
from .models import StudReg,StafReg  # Ensure you have imported the correct model

class StudentRegistrationForm(forms.ModelForm):
    year_choices = [(year, year) for year in range(1900, 2101)]

    start_year = forms.IntegerField(
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        required=True,
        label='Start Year'
    )

    end_year = forms.IntegerField(
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        required=True,
        label='End Year'
    )

    class Meta:
        model = StudReg  # Ensure the correct model is referenced
        fields = [
            'roll_no', 'name', 'gender', 'father_name', 'gurdian_no',
            'image', 'password', 'email', 'phone', 'univer_no',
            'start_year', 'end_year','course','department'
        ]
        widgets = {
            'roll_no': forms.TextInput(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'father_name': forms.TextInput(attrs={'class': 'form-control'}),
            'gurdian_no': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),  # ✅ Fixed Email Widget
            'phone': forms.TextInput(attrs={'class': 'form-control'}),  # ✅ Changed from IntegerField to TextInput
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
            'univer_no': forms.TextInput(attrs={'class': 'form-control'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'course': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'gender': 'Gender',
            'gurdian_no': 'Guardian Contact',
            'image': 'Upload Image',
        }
        
from django import forms
from .models import StudReg  # Ensure you have imported the correct model

class StudenteditRegistrationForm(forms.ModelForm):
    year_choices = [(year, year) for year in range(1900, 2101)]

    start_year = forms.IntegerField(
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        required=True,
        label='Start Year'
    )

    end_year = forms.IntegerField(
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        required=True,
        label='End Year'
    )

    class Meta:
        model = StudReg  # Ensure the correct model is referenced
        fields = [
            'roll_no', 'name', 'gender', 'father_name', 'gurdian_no',
             'email', 'phone', 'univer_no',
            'start_year', 'end_year','course','department'
        ]
        widgets = {
            'roll_no': forms.TextInput(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'father_name': forms.TextInput(attrs={'class': 'form-control'}),
            'gurdian_no': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),  # ✅ Fixed Email Widget
            'phone': forms.TextInput(attrs={'class': 'form-control'}),  # ✅ Changed from IntegerField to TextInput
            
            'univer_no': forms.TextInput(attrs={'class': 'form-control'}),
            'course': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
           
        }
        labels = {
            'gender': 'Gender',
            'gurdian_no': 'Guardian Contact',
           
        }
        
        
class StafForm(forms.ModelForm):
    class Meta:
        model = StafReg
        fields = [
            'staf_id', 'name', 'gender', 'address', 'qualification',
            'email', 'phone', 'password', 'image','course','department'
        ]
        widgets = {
            'staf_id': forms.TextInput(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'qualification': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'course': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
        }
        
class StafeditForm(forms.ModelForm):
    class Meta:
        model = StafReg
        fields = [
            'staf_id', 'name', 'gender', 'address', 'qualification',
            'email', 'phone','course','department' 
        ]
        widgets = {
            'staf_id': forms.TextInput(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'qualification': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'course': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
          
        }

        
        

        
