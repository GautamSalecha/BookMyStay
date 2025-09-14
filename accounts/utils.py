import uuid
from django.core.mail import send_mail
from django.conf import settings 
from django.utils.html import format_html
from django.utils.text import slugify
from .models import Hotel

def generaterandomtoken():
    return str(uuid.uuid4())


def SendEmailToken(email, token):
    subject = "Verify your BookMyStay Account ✨"
    verification_link = f"http://127.0.0.1:8000/accounts/verify-account/{token}"

    # Plain text fallback
    plain_message = f"Please verify your account: {verification_link}"

    # HTML message
    html_message = format_html(
        f"""
        <h2>Welcome to <b>BookMyStay</b> 🏨</h2>
        <p>Thank you for registering with us.</p>
        <p>Please verify your email address by clicking the link below:</p>
        <p><a href="{verification_link}" 
              style="background:#4CAF50;color:white;padding:10px 20px;text-decoration:none;border-radius:5px;">
              Verify My Account
        </a></p>
        <br>
        <p>If you did not create this account, you can ignore this email.</p>
        <br>
        <p>Best regards,<br><b>The BookMyStay Team</b></p>
        """
    )

    send_mail(
        subject,
        plain_message,               # plain text version
        settings.EMAIL_HOST_USER,    # from email
        [email],                     # recipient_list MUST be a list
        fail_silently=False,
        html_message=html_message    # HTML version
    )

def SendVendorEmailToken(email, token):
    subject = "Verify your BookMyStay Account ✨"
    verification_link = f"http://127.0.0.1:8000/accounts/verify-vendor-account/{token}"

    # Plain text fallback
    plain_message = f"Please verify your account: {verification_link}"

    # HTML message
    html_message = format_html(
        f"""
        <h2>Welcome to <b>BookMyStay</b> 🏨</h2>
        <p>Thank you for registering with us.</p>
        <p>Please verify your email address by clicking the link below:</p>
        <p><a href="{verification_link}" 
              style="background:#4CAF50;color:white;padding:10px 20px;text-decoration:none;border-radius:5px;">
              Verify My Account
        </a></p>
        <br>
        <p>If you did not create this account, you can ignore this email.</p>
        <br>
        <p>Best regards,<br><b>The BookMyStay Team</b></p>
        """
    )

    send_mail(
        subject,
        plain_message,               # plain text version
        settings.EMAIL_HOST_USER,    # from email
        [email],                     # recipient_list MUST be a list
        fail_silently=False,
        html_message=html_message    # HTML version
    )


def sendOTPtoEmail(email , otp):
    subject = "OTP for Account Login"
    message = f"""Hi, use this OTP to login

     {otp} 
    
    """
    send_mail(
       subject,
       message,
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False,
    )
def  generateSlug(hotel_name):
    slug = f"{slugify(hotel_name)}-" + str(uuid.uuid4()).split('-')[0]
    if Hotel.objects.filter(hotel_slug = slug).exists():
        return generateSlug(hotel_name)
    
    return slug 


