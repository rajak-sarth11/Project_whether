from django.shortcuts import render
from django.http import HttpResponse
from app1.models import Question
def Add_data(request):
    # name = input("Enter your name please ")
    # marks = input("Enter your marks please")
    context = {"note":"Welcome"}
    if request.method =="POST":
        name = request.POST['stud_name']
        marks = request.POST['stud_marks']

        obj = Question()
        obj.Name = name
        obj.Marks = marks
        # context = {
        #     'student_name': obj.Name,
        #     'student_marks': obj.Marks,
        #     'message': "Data successfully save ho gaya!"
        # }
        obj.save()
    obj = Question.objects.all()
    context = {
        "data" :obj
    }

    return render(request, 'data_post.html',context)

def Show_data(request):
    obj = Question.objects.all()
    # data = {obj}
    return render(request, 'show.html',{"data":obj})

    

