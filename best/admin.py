import datetime

from django.contrib import admin
from django.utils.html import format_html

from .models import Category, Taom, OvqatImg


# Register your models here.

class ImgInline(admin.StackedInline):
    model = OvqatImg
    extra = 2



@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["id",'name','type']
    ordering = ['id']
    list_display_links = ['name']


@admin.register(Taom)
class TaomAdmin(admin.ModelAdmin):
    list_display = ['id','name','ctg','get_discount','get_date','images']
    ordering = ['id','created']
    list_display_links = ['name']
    search_fields = ['name','tarif']
    list_filter = ['narx','created','ctg']
    list_per_page = 5


    inlines = [ImgInline]


    @admin.display(empty_value="---", description="Narxi")
    def get_discount(self, obj):
        hisob = int(obj.narx * (1 - obj.skidka/100))
        if obj.skidka:
            return format_html(
                f"<del style='color: red;'> {obj.narx:,} </del><br>"
                f"<span style='color:green;'>{hisob:,}</span>"
            )
        return f"{hisob:,}"

    @admin.display(empty_value="Rasm Yo'q")
    def images(self, obj):
        if obj.images.first():
            return format_html(
                f"<img src='{obj.images.first().image.url}' width='50px' height='50px'>"
            )
        return "Rasm Yo'q"

    @admin.display(description="Yaratildi")
    def get_date(self, obj):
        now = datetime.datetime.now()
        minut = int((now-obj.created).total_seconds() // 60)
        if minut == 0:
            return "Hozirgina"

        if 0 < minut < 60:
            return f"{minut} minut oldidan"
        return obj.created.strftime('%d/%m/%Y | %H:%M')



