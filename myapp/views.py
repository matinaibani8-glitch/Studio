from django.shortcuts import render,redirect
from .forms import usform,updateform,conform
from .models import usdata
from django.contrib.auth import logout
from django.core.mail import send_mail

# Create your views here.
def signup(request):
    if request.method == "POST":
        user = usform(request.POST)
        if user.is_valid():
            user.save()
            print("Record Inserted!")
            return redirect("/login")
        else:
            print(user.errors)
    return render(request,"signup.html")

def login(request):
    if request.method == "POST":
        unm = request.POST["email"]
        pas = request.POST["password"]

        user = usdata.objects.filter(email=unm,password=pas)
        #This Line is A Part of Update Profile
        uid = usdata.objects.get(email=unm)
        if user:
            request.session["user"] = unm

            #This line is A Part of Update Profile
            request.session["uid"] = uid.id

            print("Login Successfull!")
            return redirect("index")

    return render(request,"login.html")

def index(request):
    user = request.session.get("user")
    return render(request,"index.html",{"cuser":user})

def about(request):
    user = request.session.get("user")
    return render(request,"about.html",{"cuser":user})

def service(request):
    user = request.session.get("user")
    return render(request,"service.html",{"cuser":user})

def project(request):
    user = request.session.get("user")
    return render(request,"project.html",{"cuser":user})

def feature(request):
    user = request.session.get("user")
    return render(request,"feature.html",{"cuser":user})

def team(request):
    user = request.session.get("user")
    return render(request,"team.html",{"cuser":user})

def testimonial(request):
    user = request.session.get("user")
    return render(request,"testimonial.html",{"cuser":user})

def contact(request):
    user = request.session.get("user")
    if request.method == "POST":
        user = conform(request.POST)
        if user.is_valid():

            #This is The First Mail Format For User!s
            name = user.cleaned_data['name']
            sub = "Welcome!" 
            msg = f"Hi {name}\nThank you for reaching out to us!\nWe have successfully received your message through our contact form. We appreciate you taking the time to contact us.\nOur team will review your inquiry and get back to you as soon as possible.\nIf you have any additional questions, feel free to reply to this email.\nThank you for your interest and support.\nBest regards,\nThe MyStudio Team \nhttps://mystudio.pythonanywhere.com/"
            fr_mail = "pythoncs496@gmail.com"
            to_mail = [user.cleaned_data['email']]
            send_mail(subject=sub,message=msg,from_email=fr_mail,recipient_list=to_mail)
            print("Mail Send it!")

            #This is The Second Mail Format For Admin!
            email = user.cleaned_data["email"]
            subname = user.cleaned_data["sub"]
            usrmsg = user.cleaned_data["msg"]
            # print("Email: ",email)
            # print("User Subject : ",subname)
            # print("User MSG : ",usrmsg)
            sub2 = "User Has Been Fullfill Contact Form!"
            msg2 = f"user Name is:{name}\n User Mail is: {email}\nUser Subject is: {subname}\nUser Message is: {usrmsg}\n Thank You!"
            fr_mail = "pythoncs496@gmail.com"
            to_mail2 = ["matinaibani8@gmail.com"]
            send_mail(subject=sub2,message=msg2,from_email=fr_mail,recipient_list=to_mail2)
            print("Admin Mail Send it!")
            user.save()
            return redirect("/contact")
    return render(request,"contact.html",{"cuser":user})

def updateprofile(request):
    user = request.session.get("user")
    uid = request.session.get("uid")
    cid = usdata.objects.get(id=uid)
    if request.method == "POST":
        user = updateform(request.POST)
        if user.is_valid():
            update = updateform(request.POST,instance=cid)
            update.save()
            print("Record Updated!")
            return redirect("/index")
        else:
            print(user.errors)
    return render(request,"updateprofile.html",{"cuser":user,'uid':usdata.objects.get(id=uid)})

def userlogout(request):
    logout(request)
    return redirect("/login")

def test500(request):
    return render(request, "500.html", status=500)