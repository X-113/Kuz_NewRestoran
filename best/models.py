from django.db import models
from .auth_models import User

# Create your models here.

class Category(models.Model):
    types_choices = [
        ("fast-food","Fast-food"),
        ("an'anaviy","An'anaviy"),
        ("yengil","Yengil taomlar"),
        ("ichimlik","Ichimliklar"),
        ("shirinlik","Shirinliklar"),
        ("yevropa taomlar","Yevropa taomlari")
    ]

    name = models.CharField(max_length=56)
    type = models.CharField(choices= types_choices)

    def get_type(self):
        return dict(self.types_choices)[self.type]



    def __str__(self):
        return self.name


class Taom(models.Model):
    name = models.CharField(max_length=256)
    tarif = models.TextField()
    narx = models.PositiveIntegerField()
    ctg = models.ForeignKey(Category, on_delete= models.CASCADE, related_name="ovqat")
    skidka = models.SmallIntegerField(default=0, verbose_name="Skidka(%)")
    created = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name

    def original_price(self):
        if self.skidka:
            narxi = self.narx * (1 - self.skidka/100)
            return f"{int(narxi):,}"
        return f"{self.narx:,}"

    def first_image(self):
        if self.images.first():
            return self.images.first().image

class OvqatImg(models.Model):
    taom = models.ForeignKey(Taom, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="taom/")

