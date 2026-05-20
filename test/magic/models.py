from django.db import models
class Student(models.Model):
    rol_no = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=200)

class info(models.Model):
    #One to many relation null 
    rol_no = models.ForeignKey(Student,on_delete=models.SET_NULL,null=True ,blank=True)
    # rol_no = models.ForeignKey(Student,on_delete=models.SET_DEFAULT)

    # rol_no = models.ForeignKey(Student,on_delete=models.PROTECT)



    #One to one 
    # rol_no = models.OneToOneField(Student,on_delete = models.SET_NULL, null=True, blank=True)
    
    #Many to Many
    # rol_no = models.ManyToManyField(Student)

    #on delete Cascade
    # rol_no = models.ForeignKey(Student,on_delete=models.CASCADE)
    # agr ham parent bala delete karenge to child bhi sare delete ho jaege 

    #NULL
    # SET ke andar ek value ya function pass karna zaroori hai
    rol_no = models.ForeignKey(Student,  on_delete=models.SET_DEFAULT,
    default=1, null=True, blank=True)  
    # state = models.CharField(max_length=200)

    # http://127.0.0.1:8000/m/info/           