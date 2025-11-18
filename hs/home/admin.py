from django.contrib import admin

# Register your models here.


from .models import departments,doctors,book

admin.site.register(departments)
admin.site.register(doctors)
class bookadmin(admin.ModelAdmin):
    list_display =('id','p_name','p_phone','p_email','p_doc','date','bookedon')

admin.site.register(book,bookadmin)
