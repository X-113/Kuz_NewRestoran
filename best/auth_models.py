from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models


class CustomUserManager(UserManager):
    def create_user(self, phone, password, **extra_fields):
        user = self.model(
            phone=phone,
            **extra_fields
        )
        user.set_password(str(password))
        user.save()
        return user

    def create_superuser(self, phone, password, **extra_fields):
        extra_fields['is_superuser'] = True
        extra_fields['is_staff'] = True
        return self.create_user(phone=phone, password=password, **extra_fields)


class User(AbstractUser):
    #yangilar
    phone = models.CharField(max_length=15, unique=True)
    fio = models.CharField(max_length=56, verbose_name="FIO")
    yosh = models.IntegerField(default=0)



    #kerakli
    is_staff = models.BooleanField(default=False) #bu xodim!
    is_superuser = models.BooleanField(default=False) #bu admin!
    is_active = models.BooleanField(default=True) #bu ban, delete_account bo'lshi mumkin!



    #keraksizlar
    username = None
    email = None
    first_name = None
    last_name = None



    #qo'shimcha
    objects = CustomUserManager()

    USERNAME_FIELD = "phone"
    REQUIRED_FIELDS = ["yosh"]


