# File: hotel/admin.py

from django.contrib import admin
from django.utils.html import format_html
from .models import (
    RoomCategory, Room, Booking, DiningVenue,
    SpaTreatment, GalleryImage, Testimonial,
    ContactEnquiry, LocationEnquiry, SpecialOffer, EventEnquiry
)


# ===== ROOM CATEGORY =====
@admin.register(RoomCategory)
class RoomCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'category_type', 'created_at']
    prepopulated_fields = {'slug': ('name',)}

    def save_model(self, request, obj, form, change):
        obj.save()


# ===== ROOM =====
@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['name', 'room_number', 'category', 'get_formatted_price', 'status', 'is_featured']
    list_filter = ['status', 'category', 'is_featured']
    search_fields = ['name', 'room_number']
    list_editable = ['status', 'is_featured']

    fieldsets = (
        ('Basic Info', {
            'fields': ('category', 'name', 'room_number', 'description', 'short_description', 'image_url')
        }),
        ('Pricing & Size', {
            'fields': ('price_per_night', 'size_sqm', 'max_occupancy', 'floor_number')
        }),
        ('Amenities', {
            'fields': (
                'has_wifi', 'has_ac', 'has_jacuzzi', 'has_butler',
                'has_smart_tv', 'has_minibar', 'has_balcony',
                'has_pool_access', 'has_lounge_access'
            )
        }),
        ('Status', {
            'fields': ('status', 'is_featured')
        }),
    )

    def save_model(self, request, obj, form, change):
        obj.save()


# ===== BOOKING =====
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = [
        'booking_reference', 'get_full_name', 'room',
        'check_in_date', 'check_out_date', 'total_amount', 'status'
    ]
    list_filter = ['status', 'check_in_date']
    search_fields = ['booking_reference', 'first_name', 'last_name', 'email']

    # Yeh fields auto-calculate hoti hain — isliye readonly
    readonly_fields = ['booking_reference', 'total_nights', 'total_amount', 'tax_amount', 'booked_at']

    fieldsets = (
        ('Guest Information', {
            'fields': ('title', 'first_name', 'last_name', 'email', 'phone', 'nationality', 'id_proof_number')
        }),
        ('Booking Details', {
            'fields': ('room', 'check_in_date', 'check_out_date', 'num_adults', 'num_children', 'special_requests')
        }),
        ('Financial Summary (Auto-calculated)', {
            'fields': ('price_per_night', 'total_nights', 'tax_amount', 'discount_amount', 'total_amount'),
            'classes': ('collapse',),
        }),
        ('Status & Reference', {
            'fields': ('status', 'booking_reference', 'booked_at')
        }),
    )

    def save_model(self, request, obj, form, change):
        # Pehle check karo ki check_in aur check_out dono hain
        if obj.check_in_date and obj.check_out_date:
            obj.calculate_totals()  # totals manually recalculate karo
        obj.save()


# ===== DINING VENUE =====
@admin.register(DiningVenue)
class DiningVenueAdmin(admin.ModelAdmin):
    list_display = ['name', 'venue_type', 'cuisine', 'is_active', 'is_featured']
    list_filter = ['venue_type', 'is_active']
    prepopulated_fields = {'slug': ('name',)}

    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'slug', 'venue_type', 'tagline', 'description', 'cuisine', 'image_url')
        }),
        ('Details', {
            'fields': ('seating_capacity', 'dress_code', 'is_active', 'is_featured')
        }),
        ('Timings', {
            'fields': ('is_open_24hrs', 'lunch_opening', 'lunch_closing', 'dinner_opening', 'dinner_closing')
        }),
    )

    def save_model(self, request, obj, form, change):
        obj.save()


# ===== SPA TREATMENT =====
@admin.register(SpaTreatment)
class SpaTreatmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'treatment_type', 'duration_minutes', 'get_formatted_price', 'is_signature', 'is_active']
    list_filter = ['treatment_type', 'is_signature', 'is_active']

    def save_model(self, request, obj, form, change):
        obj.save()


# ===== GALLERY IMAGE =====
@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['caption', 'category', 'is_featured', 'display_order', 'image_preview']
    list_filter = ['category', 'is_featured']
    list_editable = ['display_order', 'is_featured']

    def image_preview(self, obj):
        if obj.image_url:
            return format_html('<img src="{}" width="60" height="40" style="object-fit:cover; border-radius:4px;" />', obj.image_url)
        return "No Image"
    image_preview.short_description = 'Preview'

    def save_model(self, request, obj, form, change):
        obj.save()


# ===== TESTIMONIAL =====
@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['guest_name', 'get_stars', 'is_approved', 'is_featured', 'created_at']
    list_filter = ['is_approved', 'is_featured', 'rating']
    list_editable = ['is_approved', 'is_featured']

    def save_model(self, request, obj, form, change):
        # guest_initials auto-set hoti hai model ke save() mein
        obj.save()


# ===== CONTACT ENQUIRY =====
@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'email', 'subject', 'status', 'submitted_at']
    list_filter = ['status', 'subject']
    search_fields = ['first_name', 'last_name', 'email']
    readonly_fields = ['submitted_at']  # Auto timestamp — change nahi hoga

    def save_model(self, request, obj, form, change):
        obj.save()


# ===== HOTEL LOCATION =====
@admin.register(LocationEnquiry)
class LocationEnquiryAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'email', 'phone', 'hotel_name', 'city', 'state', 'enquiry_type', 'status', 'submitted_at']
    list_filter = ['status', 'enquiry_type', 'state', 'city']
    search_fields = ['first_name', 'last_name', 'email', 'hotel_name', 'city']
    readonly_fields = ['submitted_at']
    list_editable = ['status']
    
    def get_full_name(self, obj):
        return obj.get_full_name()
    get_full_name.short_description = 'Guest Name'

# ===== SPECIAL OFFER =====
@admin.register(SpecialOffer)
class SpecialOfferAdmin(admin.ModelAdmin):
    list_display = ['title', 'offer_type', 'discount_percent', 'valid_from', 'valid_to', 'is_active', 'is_valid_today']
    list_filter = ['offer_type', 'is_active']
    list_editable = ['is_active']

    def is_valid_today(self, obj):
        valid = obj.is_valid_today()
        color = 'green' if valid else 'red'
        text = '✔ Valid' if valid else '✘ Expired'
        return format_html('<span style="color:{}">{}</span>', color, text)
    is_valid_today.short_description = 'Valid Today?'

    def save_model(self, request, obj, form, change):
        obj.save()


# ===== EVENT ENQUIRY =====
@admin.register(EventEnquiry)
class EventEnquiryAdmin(admin.ModelAdmin):
    list_display = ['organizer_name', 'event_type', 'event_date', 'expected_guests', 'is_contacted']
    list_filter = ['event_type', 'is_contacted']
    list_editable = ['is_contacted']
    readonly_fields = ['submitted_at']

    def save_model(self, request, obj, form, change):
        obj.save()