# File: hotel/models.py

from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator


# ===== ROOM CATEGORY =====
class RoomCategory(models.Model):
    CATEGORY_CHOICES = [
        ('suite', 'Suite'),
        ('deluxe', 'Deluxe Room'),
        ('luxury', 'Luxury Room'),
        ('presidential', 'Presidential'),
        ('heritage', 'Heritage Room'),
    ]
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    category_type = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='deluxe')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Room Category'
        verbose_name_plural = 'Room Categories'
        ordering = ['name']

    def __str__(self):
        return self.name


# ===== ROOM =====
class Room(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('booked', 'Booked'),
        ('maintenance', 'Under Maintenance'),
    ]

    category = models.ForeignKey(RoomCategory, on_delete=models.SET_NULL, null=True, related_name='rooms')
    name = models.CharField(max_length=200)
    room_number = models.CharField(max_length=10, unique=True)
    description = models.TextField()
    short_description = models.CharField(max_length=300, blank=True)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    size_sqm = models.PositiveIntegerField(help_text='Size in square meters')
    max_occupancy = models.PositiveIntegerField(default=2)
    floor_number = models.PositiveIntegerField(default=1)
    image_url = models.URLField(max_length=500, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')

    has_wifi = models.BooleanField(default=True)
    has_ac = models.BooleanField(default=True)
    has_jacuzzi = models.BooleanField(default=False)
    has_butler = models.BooleanField(default=False)
    has_smart_tv = models.BooleanField(default=True)
    has_minibar = models.BooleanField(default=True)
    has_balcony = models.BooleanField(default=False)
    has_pool_access = models.BooleanField(default=False)
    has_lounge_access = models.BooleanField(default=False)

    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Room'
        verbose_name_plural = 'Rooms'
        ordering = ['price_per_night']

    def __str__(self):
        return f'{self.name} — Room {self.room_number}'

    def get_formatted_price(self):
        return f'₹{int(self.price_per_night):,}'

    def get_amenities_list(self):
        amenities = []
        if self.has_wifi: amenities.append('WiFi')
        if self.has_ac: amenities.append('AC')
        if self.has_jacuzzi: amenities.append('Jacuzzi')
        if self.has_butler: amenities.append('Butler')
        if self.has_smart_tv: amenities.append('Smart TV')
        if self.has_minibar: amenities.append('Mini Bar')
        if self.has_balcony: amenities.append('Balcony')
        if self.has_pool_access: amenities.append('Pool Access')
        if self.has_lounge_access: amenities.append('Lounge Access')
        return amenities


# ===== BOOKING =====
class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('checked_in', 'Checked In'),
        ('checked_out', 'Checked Out'),
        ('cancelled', 'Cancelled'),
    ]
    TITLE_CHOICES = [
        ('mr', 'Mr.'), ('mrs', 'Mrs.'), ('ms', 'Ms.'), ('dr', 'Dr.'), ('prof', 'Prof.'),
    ]

    title = models.CharField(max_length=10, choices=TITLE_CHOICES, default='mr')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    nationality = models.CharField(max_length=100, blank=True)
    id_proof_number = models.CharField(max_length=50, blank=True)

    room = models.ForeignKey(Room, on_delete=models.PROTECT, related_name='bookings')
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    num_adults = models.PositiveIntegerField(default=1)
    num_children = models.PositiveIntegerField(default=0)
    special_requests = models.TextField(blank=True)

    total_nights = models.PositiveIntegerField(default=1)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    booking_reference = models.CharField(max_length=20, unique=True, blank=True)
    booked_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Booking'
        verbose_name_plural = 'Bookings'
        ordering = ['-booked_at']

    def __str__(self):
        return f'Booking #{self.booking_reference} — {self.first_name} {self.last_name}'

    def get_full_name(self):
        return f'{self.get_title_display()} {self.first_name} {self.last_name}'

    def calculate_totals(self):
        delta = (self.check_out_date - self.check_in_date)
        self.total_nights = delta.days if delta.days > 0 else 1
        self.price_per_night = self.room.price_per_night
        subtotal = self.price_per_night * self.total_nights
        self.tax_amount = round(subtotal * 18 / 100, 2)
        self.total_amount = subtotal + self.tax_amount - self.discount_amount

    def save(self, *args, **kwargs):
        if not self.booking_reference:
            import random, string
            ref = 'ITCRB' + ''.join(random.choices(string.digits, k=8))
            self.booking_reference = ref
        if self.check_in_date and self.check_out_date:
            self.calculate_totals()
        super().save(*args, **kwargs)


# ===== DINING VENUE =====
class DiningVenue(models.Model):
    VENUE_TYPE_CHOICES = [
        ('restaurant', 'Restaurant'), ('bar', 'Bar & Lounge'), ('cafe', 'Café'),
        ('poolside', 'Poolside'), ('rooftop', 'Rooftop'), ('all_day', 'All Day Dining'),
    ]
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    venue_type = models.CharField(max_length=30, choices=VENUE_TYPE_CHOICES, default='restaurant')
    tagline = models.CharField(max_length=300, blank=True)
    description = models.TextField()
    cuisine = models.CharField(max_length=200, blank=True)
    seating_capacity = models.PositiveIntegerField(default=50)
    dress_code = models.CharField(max_length=100, blank=True, default='Smart Casual')
    image_url = models.URLField(max_length=500, blank=True)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    lunch_opening = models.TimeField(null=True, blank=True)
    lunch_closing = models.TimeField(null=True, blank=True)
    dinner_opening = models.TimeField(null=True, blank=True)
    dinner_closing = models.TimeField(null=True, blank=True)
    is_open_24hrs = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Dining Venue'
        verbose_name_plural = 'Dining Venues'
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_timing_display(self):
        if self.is_open_24hrs:
            return 'Open 24 Hours'
        timings = []
        if self.lunch_opening and self.lunch_closing:
            timings.append(f'Lunch: {self.lunch_opening.strftime("%I:%M %p")} – {self.lunch_closing.strftime("%I:%M %p")}')
        if self.dinner_opening and self.dinner_closing:
            timings.append(f'Dinner: {self.dinner_opening.strftime("%I:%M %p")} – {self.dinner_closing.strftime("%I:%M %p")}')
        return ' | '.join(timings) if timings else 'Timings not available'


# ===== SPA TREATMENT =====
class SpaTreatment(models.Model):
    TREATMENT_TYPE_CHOICES = [
        ('ayurvedic', 'Ayurvedic'), ('massage', 'Massage'), ('facial', 'Facial'),
        ('body', 'Body Treatment'), ('couple', 'Couple Treatment'),
        ('detox', 'Detox'), ('yoga', 'Yoga & Meditation'),
    ]
    name = models.CharField(max_length=200)
    treatment_type = models.CharField(max_length=30, choices=TREATMENT_TYPE_CHOICES, default='massage')
    description = models.TextField()
    duration_minutes = models.PositiveIntegerField(default=60)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    icon_class = models.CharField(max_length=100, default='fas fa-spa')
    is_signature = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Spa Treatment'
        verbose_name_plural = 'Spa Treatments'
        ordering = ['price']

    def __str__(self):
        return self.name

    def get_formatted_price(self):
        return f'₹{int(self.price):,}'

    def get_duration_display_str(self):
        if self.duration_minutes >= 60:
            hrs = self.duration_minutes // 60
            mins = self.duration_minutes % 60
            if mins:
                return f'{hrs} hr {mins} min'
            return f'{hrs} Hour{"s" if hrs > 1 else ""}'
        return f'{self.duration_minutes} Minutes'


# ===== GALLERY IMAGE =====
class GalleryImage(models.Model):
    CATEGORY_CHOICES = [
        ('lobby', 'Lobby & Common Areas'), ('rooms', 'Rooms & Suites'),
        ('dining', 'Dining'), ('spa', 'Spa & Wellness'),
        ('pool', 'Pool & Recreation'), ('events', 'Events & Banquets'),
        ('exterior', 'Exterior & Gardens'),
    ]
    caption = models.CharField(max_length=200)
    image_url = models.URLField(max_length=500)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='lobby')
    alt_text = models.CharField(max_length=200, blank=True)
    is_featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Gallery Image'
        verbose_name_plural = 'Gallery Images'
        ordering = ['display_order', '-uploaded_at']

    def __str__(self):
        return self.caption


# ===== TESTIMONIAL =====
class Testimonial(models.Model):
    guest_name = models.CharField(max_length=200)
    guest_initials = models.CharField(max_length=5, blank=True)
    guest_role = models.CharField(max_length=200, blank=True)
    review_text = models.TextField()
    rating = models.PositiveIntegerField(default=5, validators=[MinValueValidator(1), MaxValueValidator(5)])
    stay_date = models.DateField(null=True, blank=True)
    is_approved = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Testimonial'
        verbose_name_plural = 'Testimonials'
        ordering = ['display_order', '-created_at']

    def __str__(self):
        return f'{self.guest_name} — {self.rating}★'

    def get_stars(self):
        return '★' * self.rating + '☆' * (5 - self.rating)

    def save(self, *args, **kwargs):
        if not self.guest_initials and self.guest_name:
            parts = self.guest_name.strip().split()
            if len(parts) >= 2:
                self.guest_initials = (parts[0][0] + parts[-1][0]).upper()
            else:
                self.guest_initials = parts[0][:2].upper()
        super().save(*args, **kwargs)


# ===== CONTACT ENQUIRY =====
class ContactEnquiry(models.Model):
    SUBJECT_CHOICES = [
        ('reservation', 'Room Reservation'), ('dining', 'Dining Reservation'),
        ('spa', 'Spa Booking'), ('wedding', 'Wedding & Events'),
        ('corporate', 'Corporate Enquiry'), ('general', 'General Enquiry'),
        ('feedback', 'Feedback'),
    ]
    STATUS_CHOICES = [
        ('new', 'New'), ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'), ('closed', 'Closed'),
    ]
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=30, choices=SUBJECT_CHOICES, default='general')
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    submitted_at = models.DateTimeField(auto_now_add=True)
    responded_at = models.DateTimeField(null=True, blank=True)
    admin_notes = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Contact Enquiry'
        verbose_name_plural = 'Contact Enquiries'
        ordering = ['-submitted_at']

    def __str__(self):
        return f'{self.first_name} {self.last_name} — {self.get_subject_display()}'

    def get_full_name(self):
        return f'{self.first_name} {self.last_name}'


# ===== HOTEL LOCATION =====
class HotelLocation(models.Model):
    STATUS_CHOICES = [
        ('flagship', 'Flagship'), ('open', 'Open'),
        ('coming_soon', 'Coming Soon'), ('renovation', 'Under Renovation'),
    ]
    hotel_name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    total_rooms = models.PositiveIntegerField(default=0)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    image_url = models.URLField(max_length=500, blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Hotel Location'
        verbose_name_plural = 'Hotel Locations'
        ordering = ['display_order', 'state']

    def __str__(self):
        return f'{self.hotel_name} — {self.city}, {self.state}'


# ===== LOCATION ENQUIRY (NEW) =====
class LocationEnquiry(models.Model):
    ENQUIRY_TYPE_CHOICES = [
        ('room_booking', 'Room Booking'),
        ('dining', 'Dining Reservation'),
        ('spa', 'Spa Appointment'),
        ('wedding', 'Wedding & Events'),
        ('corporate', 'Corporate Stay'),
        ('general', 'General Information'),
    ]
    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    enquiry_type = models.CharField(max_length=30, choices=ENQUIRY_TYPE_CHOICES, default='general')
    hotel_name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    check_in = models.DateField(null=True, blank=True)
    check_out = models.DateField(null=True, blank=True)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    submitted_at = models.DateTimeField(auto_now_add=True)
    admin_notes = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Location Enquiry'
        verbose_name_plural = 'Location Enquiries'
        ordering = ['-submitted_at']

    def __str__(self):
        return f'{self.first_name} {self.last_name} — {self.hotel_name} ({self.city})'

    def get_full_name(self):
        return f'{self.first_name} {self.last_name}'

    def get_nights(self):
        if self.check_in and self.check_out:
            return (self.check_out - self.check_in).days
        return None


# ===== SPECIAL OFFER =====
class SpecialOffer(models.Model):
    OFFER_TYPE_CHOICES = [
        ('seasonal', 'Seasonal Offer'), ('honeymoon', 'Honeymoon Package'),
        ('anniversary', 'Anniversary Package'), ('weekend', 'Weekend Getaway'),
        ('corporate', 'Corporate Package'), ('festival', 'Festival Special'),
    ]
    title = models.CharField(max_length=200)
    offer_type = models.CharField(max_length=30, choices=OFFER_TYPE_CHOICES, default='seasonal')
    description = models.TextField()
    short_description = models.CharField(max_length=300, blank=True)
    discount_percent = models.PositiveIntegerField(
        default=10, validators=[MinValueValidator(1), MaxValueValidator(90)])
    valid_from = models.DateField()
    valid_to = models.DateField()
    image_url = models.URLField(max_length=500, blank=True)
    terms_conditions = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Special Offer'
        verbose_name_plural = 'Special Offers'
        ordering = ['-valid_from']

    def __str__(self):
        return f'{self.title} ({self.discount_percent}% off)'

    def is_valid_today(self):
        today = timezone.now().date()
        return self.valid_from <= today <= self.valid_to and self.is_active


# ===== EVENT ENQUIRY =====
class EventEnquiry(models.Model):
    EVENT_TYPE_CHOICES = [
        ('wedding', 'Wedding'), ('reception', 'Wedding Reception'),
        ('corporate', 'Corporate Conference'), ('gala', 'Gala Dinner'),
        ('birthday', 'Birthday Celebration'), ('anniversary', 'Anniversary'),
        ('social', 'Social Event'), ('other', 'Other'),
    ]
    organizer_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    event_type = models.CharField(max_length=30, choices=EVENT_TYPE_CHOICES, default='wedding')
    event_date = models.DateField()
    expected_guests = models.PositiveIntegerField()
    budget_range = models.CharField(max_length=100, blank=True)
    special_requirements = models.TextField(blank=True)
    is_contacted = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Event Enquiry'
        verbose_name_plural = 'Event Enquiries'
        ordering = ['-submitted_at']

    def __str__(self):
        return f'{self.organizer_name} — {self.get_event_type_display()} on {self.event_date}'
