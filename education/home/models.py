from django.db import models

# Create your models here.
class StudReg(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
       
    ]
    
    roll_no = models.CharField(max_length=50,primary_key=True)
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    univer_no=models.CharField(max_length=50)
    course=models.CharField(max_length=50)
    department=models.CharField(max_length=50)
    father_name = models.CharField(max_length=100)
    gurdian_no = models.CharField(max_length=15)
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    image = models.ImageField(upload_to='student_images/')
    password = models.CharField(max_length=100)
    start_year = models.PositiveIntegerField(null=False, blank=False)
    end_year = models.PositiveIntegerField(null=False, blank=False)
    
   
   
    def  __str__(self):
        return self.name 
    
    def get_duration(self):
        return f"{self.start_year} - {self.end_year}"
    
    
class StafReg(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
       
    ]
    
    staf_id = models.CharField(max_length=50,primary_key=True)
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    address=models.CharField(max_length=50)
    course=models.CharField(max_length=50)
    department=models.CharField(max_length=50)
    qualification=models.CharField(max_length=50)
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    image = models.ImageField(upload_to='staf_images/')
    password = models.CharField(max_length=100)

    def  __str__(self):
        return self.name 
    
 
