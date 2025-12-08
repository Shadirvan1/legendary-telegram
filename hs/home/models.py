from django.db import models

# Create your models here.

class departments(models.Model):
    dep_name = models.CharField(max_length=100)
    dep_description = models.TextField()
    
    def __str__(self):
        return self.dep_name

class doctors(models.Model):
    doc_name = models.CharField(max_length=200)
    doc_spec = models.CharField(max_length=200)
    dep_name = models.ForeignKey(departments,on_delete = models.CASCADE)
    doc_image = models.ImageField(upload_to = 'doctors')
    def __str__(self):
        return 'Dr  ' + self.doc_name + ' - (' + self.doc_spec + ')'

class book(models.Model):
    p_name =models.CharField(max_length=200)

    p_phone = models.CharField(max_length=10)
    p_email = models.EmailField()
    p_doc =models.ForeignKey(doctors,on_delete=models.CASCADE)
    date = models.DateField()
    bookedon = models.DateField(auto_now=True)


class contact_user(models.Model):
    name = models.CharField(max_length=20)
    message = models.CharField(max_length=200)
    
class reister_model(models.Model):
    username = models.CharField(max_length=24)
    password = models.CharField(max_length=24)