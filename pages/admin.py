from django.contrib import admin
from .models import Finalist
from .utils import generate_qr_code

@admin.action(description="Generate QR codes")
def generate_qr_codes(modeladmin, request, queryset):
    for finalist in queryset:
        generate_qr_code(finalist)
        finalist.save()

class FinalistAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'qr_code')
    actions = [generate_qr_codes]

admin.site.register(Finalist, FinalistAdmin)