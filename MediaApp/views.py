from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import login,hashers,logout
from .models import Post,Follow
from hashlib import sha512
def password_encoder(password:str):
    return sha512(password.encode()).hexdigest()


# Create your views here.
def home(request):
    if request.method == "POST":
        if request.user.is_anonymous:
            return redirect("signup_")
        text = request.POST.get("content")
        Post.objects.create(Creature = request.user,caption = "SOmething",title = text)
    posts = Post.objects.all()
    return render(request,'home.html',{"posts":posts})

def Login(request):
    if request.method == 'POST':
        user_n=request.POST.get('username')
        user_p = request.POST.get('password')
        user_p = password_encoder(user_p)
        user_fname = request.POST.get('first_name')
        user_lname = request.POST.get('last_name')
        use =User.objects.create(username=user_n,password=user_p , first_name=user_fname,last_name=user_lname)
        login(request,use)
        return redirect('profile/'+use.username)
    return render(request,'login.html')

def Signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        password = password_encoder(password)
        user = User.objects.filter(username = username,password = password).first()
        if user:
            login(request,user)
            return redirect("profile/"+user.username)
    return render(request,"signup.html")

def profile(request,username):
    try:
        person = User.objects.filter(username = username).first()
        following = Follow.objects.filter(following=person).all()
        follower = Follow.objects.filter(follower = person).all()
        is_followed = Follow.objects.filter(follower = person,following = request.user)
    except:
        None
    return render(request,"profile.html",{"person":  person,"follower":len(following),"following":len(follower)})

def delete_post(request,id):
    
    objec = Post.objects.filter(id = id).first()
    if request.user == objec.Creature:
        objec.delete()
    else:
        if request.user.is_anonymous:
            return redirect("login")
        return HttpResponse("<h1>You are not allowed to delete this</h1>")
    return redirect("Home")

def Logout(request):
    logout(request)
    return redirect("Home")

def follow(request,username):
    if request.user.is_anonymous:
        redirect("signup_")
    Creature = User.objects.filter(username = username).first()
    user = request.user
    print(Creature.username)
    Follow.objects.create(follower = user, following = Creature)
    return redirect("Home")

def like_p(request,id):
    if request.user.is_anonymous:
        return redirect("signup_")
    post = Post.objects.filter(id = id).first()
    post.like.add(request.user)
    return redirect("Home")