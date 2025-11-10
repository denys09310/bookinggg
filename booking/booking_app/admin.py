from django.contrib import admin

# Register your models here.
from .models import Room 
admin.site.register(Room)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('room', 'user', 'check_in', 'check_out', 'persons', 'phone_number', 'created_at')
    list_filter = ('check_in', 'check_out', 'created_at')
    search_fields = ('room__title', 'user__username', 'phone_number')
# admin.site.register(Booking, BookingAdmin)