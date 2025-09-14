from django.shortcuts import render , redirect
from django.http import HttpResponseRedirect, JsonResponse
from .models import Hotel_User , HotelVendor , Hotel , Ameneties , ImageHotels
from django.db.models import Q
from django.contrib import messages
from .utils import generaterandomtoken , SendEmailToken ,sendOTPtoEmail , SendVendorEmailToken , generateSlug
from django.http import HttpResponse
from django.contrib.auth import authenticate , login
import random
from django.contrib.auth.decorators import login_required


def index(request):
    return render(request, 'index.html')


def health_check(request):
    return JsonResponse({"status": "ok"})

def login_pg(request):

    print(request.method)
    if request.method == 'POST':
        
        email = request.POST.get('email')
        password = request.POST.get('password')

        hotel_user = Hotel_User.objects.filter(email = email)

        if not hotel_user.exists():
            messages.warning(request, "No account found")
            return redirect('/accounts/login')
        if not hotel_user[0].is_verified:
            messages.warning(request, "Please verify your account !!! ")
            return redirect('/accounts/login')
        
        hotel_user = authenticate(username=hotel_user[0].username , password = password)

        if hotel_user:
            messages.success(request, "you have logged in ")
            login(request , hotel_user)
            return redirect('/accounts/dashboard')
        
        messages.warning(request, "Invalid atempt ")
        return redirect('/accounts/login')
    
    return render(request, 'login.html')

@login_required(login_url='login')
def dashboard(request):
    return render(request , 'dashboard.html')

def register_pg(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')

        hotel_user = Hotel_User.objects.filter(Q(email = email) | Q(phone_number = phone_number))

        if hotel_user.exists():
            messages.warning(request, "Account exists with email or Phone Number")
            return redirect('/accounts/register')
        
        hotel_user = Hotel_User.objects.create(
            username=phone_number,
            first_name=first_name,
            last_name= last_name,
            email= email,
            phone_number = phone_number,          
            email_token = generaterandomtoken(),
        ) 
        hotel_user.set_password(password)
        hotel_user.save()

        SendEmailToken(email , hotel_user.email_token)

        messages.success(request, "Code send to your email")
        return redirect('/accounts/register')
    return render(request, 'register.html')

def verify_email_token(request ,  token):
    try:
        print('the token is     :  ',token)
        hotel_user = Hotel_User.objects.get(email_token = token)
        print('data is  : ',hotel_user)
        hotel_user.is_verified = True
        hotel_user.save()
        messages.success(request, "Email varified")
        
        return redirect('/accounts/login/')
    except Exception as e:
        return HttpResponse('invalid Token')
    
def verify_email_token_vendor(request ,  token):
    try:
        print('the token is     :  ',token)
        hotel_user = HotelVendor.objects.get(email_token = token)
        print('data is  : ',hotel_user)
        hotel_user.is_verified = True
        print('hotel veron user data is ' , HotelVendor.objects.all())
        hotel_user.save()
        messages.success(request, "Email varified")
        
        return redirect('/accounts/login-vendor/')
    except Exception as e:
        return HttpResponse('invalid Token')
    
def send_otp(request, email):
    hotel_user = Hotel_User.objects.filter(
            email = email)
    if not hotel_user.exists():
            messages.warning(request, "No Account Found.")
            return redirect('/accounts/login/')

    otp =  random.randint(1000 , 9999)
    hotel_user.update(otp =otp)

    sendOTPtoEmail(email , otp)

    return redirect(f'/accounts/verify-otp/{email}/')

def verify_otp(request , email):
    if request.method == "POST":
        otp  = request.POST.get('otp')
        hotel_user = Hotel_User.objects.get(email = email)

        if otp == hotel_user.otp:
            messages.success(request, "Login Success")
            login(request , hotel_user)
            return redirect('/accounts/login/')
        
        messages.warning(request, "Wrong OTP")
        return redirect(f'/accounts/verify-otp/{email}/')
    
    return render(request , 'verify_otp.html')

def verify_otp(request , email):
    if request.method == "POST":
        otp  = request.POST.get('otp')
        hotel_user = Hotel_User.objects.get(email = email)

        if otp == hotel_user.otp:
            messages.success(request, "Login Success")
            login(request , hotel_user)
            return redirect('/accounts/login/')
        
        messages.warning(request, "Wrong OTP")
        return redirect(f'/accounts/verify-otp/{email}/')
    
    return render(request , 'verify_otp.html')




def register_vendor(request):
    if request.method == "POST":

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        business_name = request.POST.get('business_name')

        email = request.POST.get('email')
        password = request.POST.get('password')
        phone_number = request.POST.get('phone_number')

        hotel_user = Hotel_User.objects.filter(
            Q(email = email) | Q(phone_number  = phone_number)
        )

        if hotel_user.exists():
            messages.warning(request, "Account exists with Email or Phone Number.")
            return redirect('/accounts/register-vendor/')

        hotel_user = HotelVendor.objects.create(
            username = phone_number,
            first_name = first_name,
            last_name = last_name,
            email = email,
            phone_number = phone_number,
            business_name = business_name,
            email_token = generaterandomtoken()
        )
        hotel_user.set_password(password)
        hotel_user.save()

        SendVendorEmailToken(email , hotel_user.email_token)

        messages.success(request, "An email Sent to your Email")
        return redirect('/accounts/login-vendor/')


    return render(request, 'vendor/register_vendor.html')


def login_vendor(request):    
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        hotel_user = HotelVendor.objects.filter(
            email = email)


        if not hotel_user.exists():
            messages.warning(request, "No Account Found.")
            return redirect('/accounts/login-vendor/')

        if not hotel_user[0].is_verified:
            messages.warning(request, "Account not verified")
            return redirect('/accounts/login-vendor/')

        hotel_user = authenticate(username = hotel_user[0].username , password=password)

        if hotel_user:
            login(request , hotel_user)
            return redirect('/accounts/vendor-dashboard/')

        messages.warning(request, "Invalid credentials")
        return redirect('/accounts/login-vendor/')
    return render(request, 'vendor/login_vendor.html')


@login_required(login_url='login_vendor')
def dashboard_vendor(request):
    context = {'hotels' : Hotel.objects.filter(hotel_owner = request.user)}
    return render(request, 'vendor/dashboard_vendor.html', context)

@login_required(login_url='login_vendor')
def add_hotel(request):
    
    if request.method == "POST":
        hotel_name = request.POST.get('hotel_name')
        hotel_disciption = request.POST.get('hotel_disciption')
        ameneties = request.POST.getlist('ameneties')
        hotel_price =  request.POST.get('hotel_price')
        hotel_offer_price = request.POST.get('hotel_offer_price')
        hotel_location = request.POST.get('hotel_location')
        hotel_slug = generateSlug(hotel_name)
        hotel_vendor = HotelVendor.objects.get(id = request.user.id)

       
        hotel_obj = Hotel.objects.create(
            hotel_name  = hotel_name,
            hotel_disciption = hotel_disciption,
            # ameneties = ameneties ,
            hotel_price = hotel_price ,
            hotel_offer_price = hotel_offer_price,
            hotel_location = hotel_location,
            hotel_slug = hotel_slug,
            hotel_owner = hotel_vendor
            
        )
        for ameneti in ameneties:
            ameneti = Ameneties.objects.get(id = ameneti)
            hotel_obj.ameneties.add(ameneti)
            hotel_obj.save()

        
    
        messages.success(request, "Your Hotel is added")
        return redirect('/accounts/add-hotel/')
    
    ameneties = Ameneties.objects.all()
    return render(request , 'vendor/add_hotel.html' , context={'ameneties' : ameneties})

# @login_required(login_url='login_vendor')
# def upload_images(request , slug):
#     hotel_obj = Hotel.objects.get(hotel_slug = slug)

#     if request.method == "POST":
#         image = request.FILES['images']
#         print(image)
#         ImageHotels.objects.create(
#         hotel = hotel_obj,
#         image = image)
#         return HttpResponseRedirect(request.path_info)

#     return render(request , 'vendor/upload_images.html' , context={'images' : hotel_obj.hotel_images.all()})


@login_required(login_url='login_vendor')
def  upload_images(request, slug):
    hotel_obj = Hotel.objects.get(hotel_slug=slug)

    if request.method == "POST":
        files = request.FILES.getlist('images')   # match JS field name
        main_image_index = request.POST.get('main_image_index')

        saved_images = []
        for idx, file in enumerate(files):
            img_obj = ImageHotels.objects.create(
                hotel=hotel_obj,
                image=file
            )
            saved_images.append(img_obj.id)

        return JsonResponse({
            "success": True,
            "message": "Images uploaded successfully",
            "saved_images": saved_images,
            "main_image_index": main_image_index
        })

    return render(request, 'vendor/upload_images.html',
                  context={'images': hotel_obj.hotel_images.all()})
     