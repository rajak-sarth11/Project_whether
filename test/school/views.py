from django.shortcuts import render
from django.http import HttpResponse
from school.models import Sheet
            
#PRACTICE
#Getting all data
print(Sheet.objects.all().values)
for i in Sheet.objects.all():
    print(i.name,i.roll_no,i.grade,i.hindi,i.english,i.math,i.science,i.total,i.percentage)

#Getting Specifice column
print(Sheet.objects.values_list('name'))

#Getting Specific row
print(Sheet.objects.filter(name='Samrth'))
for i in Sheet.objects.filter(name='Samrth'):
    print(i.roll_no)

#Applying AND operator
print("And Operator",Sheet.objects.filter(name='Samrth',roll_no = 909).values())  

#like
print(Sheet.objects.filter(name__startswith='S'))

#order by ASC
print(Sheet.objects.all().order_by('name'))

#order by DESC
print(Sheet.objects.all().order_by('-name'))

#multiple order
print(Sheet.objects.all().order_by('name','id'))

# Exclude specific name
print(Sheet.objects.exclude(name='Samrth'))




def automate_Save(request):
    data = Data_info(request)
    obj = Sheet.objects.create(
    name=data['name'],
    grade =data['grade'],
    roll_no=data['roll_no'],
    hindi=data['hindi'],
    english=data['english'],
    math=data['math'],
    science=data['science'],
    total = data['total'],
    percentage=data['percentage']
    )
def Data_info(request):
    v_name = request.POST['stud_name']
    v_roll = request.POST['stud_roll']
    v_hindi =int(request.POST['stud_hindi'])
    v_english = int(request.POST['stud_english'])
    v_math = int(request.POST['stud_math'])
    v_science = int(request.POST['stud_science'])
    v_total = v_hindi+v_english+v_math+v_science
    v_per = (v_total)/4
    v_grade= ''
    if v_per > 75:   v_grade = 'A'
    elif v_per > 65: v_grade = 'B'
    elif v_per > 33: v_grade = 'C'
    else: v_grade = 'F'   
    data = {'name':v_name,'grade':v_grade,'roll_no':v_roll,'hindi':v_hindi,'english':v_english,'math':v_math,'science':v_science,'total':v_total,'percentage':v_per
    }
    return data

def show(request):
    data = {}
    all=Sheet.objects.all()
    if request.method =="POST":
        status= request.POST.get('action')

        if status == 'Generate Marksheet':
            Data = Data_info(request) 
            print(Data)
            automate_Save(request)
            return render(request, 'new.html',Data)   
        
        elif status == 'Data_delete':
            v_roll = request.POST['stud_roll']
            Sheet.objects.filter(roll_no=v_roll).delete()
            all=Sheet.objects.all()
            return render(request, 'new.html',{'data':all})
        
        elif status == 'Save Data':
            automate_Save(request)
            all_data =Sheet.objects.all()
            return render(request, 'new.html',{'data':all_data}) 
        
        elif status == 'Update_data':
            data = Data_info(request) 
            Sheet.objects.filter(roll_no=data['roll_no']).update(name=data['name'],
                                                        roll_no=data['roll_no'],
                                                        hindi=data['hindi'],
                                                        english=data['english'],
                                                        math=data['math'],
                                                        science=data['science'],
                                                        grade =data['grade'],
                                                        total = data['total'],
                                                        percentage=data['percentage'])
            all=Sheet.objects.all()
            return render(request, 'new.html',{'data':all})
    return render(request, 'new.html',{'data':all})

def get_single_student(request,id):
    print(id)
    # breakpoint()
    try:
        data = Sheet.objects.get(id=id)
        all_data =Sheet.objects.all()
    except Sheet.DoesNotExist:
         pass

    else:
        return render(request, 'new.html',{'edit_data': data, "edit_flag" : True, 'data': all_data})

def Search(request):
    try:
        if request.method =="POST":
            status= request.POST.get('action')
            sc = request.POST['Search']
            dt = Sheet.objects.filter(name=sc).values() | Sheet.objects.filter(roll_no = sc).values()
            return render(request, 'new.html',{'data':dt})
    
    except:
            print("Invalid")
