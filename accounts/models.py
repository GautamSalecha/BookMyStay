from django.db import models
from django.contrib.auth.models import User


class Hotel_User(User):
    profile_pic = models.ImageField(upload_to= 'profile')
    phone_number = models.CharField(max_length=100 , unique= True)
    email_token = models.CharField(max_length= 100 ,  null= True , blank= True)
    otp = models.CharField(max_length= 10,  null= True , blank= True)
    is_verified = models.BooleanField(default= False)

    class Meta : 
        db_table = "Hotel_user"

class HotelVendor(User):
    profile_picture = models.ImageField(upload_to= 'profile')
    business_name= models.CharField(max_length= 100 , null=True, blank=True)
    phone_number = models.CharField(unique= True)
    email_token = models.CharField(max_length= 100 ,  null= True , blank= True)
    otp = models.CharField(max_length= 10,  null= True , blank= True)
    is_verified = models.BooleanField(default= False)
    

    class Meta : 
        db_table = "Hotel_Vendor"


class Ameneties(models.Model):
    a_name = models.CharField(max_length= 100)
    a_icon = models.ImageField(upload_to= 'hotels')

    def __str__(self) -> str:
        return self.a_name

class Hotel(models.Model):
    hotel_name =models.CharField(max_length= 100)
    hotel_disciption =models.TextField()
    hotel_slug = models.SlugField(max_length=1000 , unique= True) 
    hotel_owner = models.ForeignKey(HotelVendor , on_delete= models.CASCADE , related_name= 'hotel')
    ameneties =  models.ManyToManyField(Ameneties) 
    hotel_price = models.FloatField()
    hotel_offer_price = models.FloatField()
    hotel_location = models.TextField()
    is_active = models.BooleanField(default=True)

    # def save(self,) -> None:
    #     from .utils import generateSlug
    #     if not self.pk :
    #         self.hotel_slug = generateSlug(self.hotel_name) 
    #     return super().save()


class ImageHotels(models.Model):
    hotel = models.ForeignKey(Hotel , on_delete= models.CASCADE , related_name= 'hotel_images')
    image = models.ImageField(upload_to= 'hotels')

class Hotel_manager(models.Model):
    hotel = models.ForeignKey(Hotel , on_delete= models.CASCADE , related_name= 'hotel_manager')
    manager_name = models.CharField(max_length=100)
    manager_contact = models.CharField(max_length= 100)
     
    
    



    


