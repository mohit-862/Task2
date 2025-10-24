from django.db import models
from django.contrib.auth.models import AbstractUser,BaseUserManager
from django.utils import timezone


# Create your models here.
class Usermanager(BaseUserManager):
    
    
    def create_user(self,phone,email,password = None, **extra_fields):
        if not phone:
            raise ValueError('Phone number is required')
        user = self.model(phone=phone,email=email, **extra_fields)
    
        user.set_password(password)
    
        user.save()
    
        return user
    

    def create_superuser(self,phone,email,password = None, **extra_fields):

        extra_fields.setdefault('is_staff', True)

        extra_fields.setdefault('is_superuser', True)

        extra_fields.setdefault('is_active', True)

        extra_fields.setdefault('slug',f"{email[:2]}slug")
        
        return self.create_user(phone,email,password, **extra_fields)





# class Account(models.Model):
#     account_name = models.CharField(max_length=30)


# class Address(models.Model):
#     address = models.CharField(max_length=100)

# class Order(models.Model):
#     Product_name = models.CharField(max_length=100)


class Customuser(AbstractUser):

    get_gender = {
        "M" : "Male",
        "F" : "Female",
    }
    phone = models.CharField(max_length=10, unique=True)
    email = models.EmailField()
    username = models.CharField(max_length=30)
    USERNAME_FIELD = 'phone'
    gender = models.CharField(max_length=1,choices=get_gender,db_default="M")

    created = models.DateTimeField(db_default=timezone.now())
    
    slug = models.SlugField(max_length=50)
    url = models.URLField(max_length=200,db_default="")
    REQUIRED_FIELDS = ['email','username']
    objects = Usermanager()

    # account = models.OneToOneField(Account,on_delete=models.CASCADE,null=True)
    # address = models.ForeignKey(Address,on_delete=models.CASCADE,null=True)
    # order  = models.ManyToManyField(Order)





    