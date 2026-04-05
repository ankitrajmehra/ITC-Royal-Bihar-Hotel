# File: hotel/views.py

from django.shortcuts import render
from django.http import JsonResponse
import json


# ===== HOME =====
def home(request):
    return render(request, 'hotel/home.html')


# ===== ABOUT =====
def about(request):
    return render(request, 'hotel/about.html')


# ===== ROOMS =====
def rooms(request):
    rooms_data = [
        {
            'name': 'Royal Suite',
            'description': 'An opulent sanctuary with panoramic views of the Ganges, adorned with handcrafted Indian art and bespoke gold-leaf ceiling murals.',
            'price': '₹45,000',
            'size': '120 sqm',
            'image': 'https://images.unsplash.com/photo-1631049307264-da0ec9d70304?w=800&q=80',
        },
        {
            'name': 'Presidential Suite',
            'description': 'The pinnacle of luxury — featuring a private butler, jacuzzi, curated Bihari artifacts, and a dedicated dining room for private dinners.',
            'price': '₹85,000',
            'size': '200 sqm',
            'image': 'https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?w=800&q=80',
        },
        {
            'name': 'Luxury King Room',
            'description': 'Spacious elegance with gold-accented interiors, premium 600-thread linen, and sweeping city skyline panoramas from every window.',
            'price': '₹18,000',
            'size': '55 sqm',
            'image': 'https://images.unsplash.com/photo-1618773928121-c32242e63f39?w=800&q=80',
        },
        {
            'name': 'Heritage Deluxe Room',
            'description': 'Inspired by Mauryan grandeur, blending intricate Madhubani motifs with modern luxury comforts and handwoven Bihari textiles.',
            'price': '₹12,000',
            'size': '40 sqm',
            'image': 'https://images.unsplash.com/photo-1590490360182-c33d57733427?w=800&q=80',
        },
        {
            'name': 'Garden View Suite',
            'description': 'Wake up to lush, fragrant Bihari gardens. Features a private terrace, in-suite fountain, and a dedicated butler on call.',
            'price': '₹32,000',
            'size': '90 sqm',
            'image': 'https://images.unsplash.com/photo-1512918728675-ed5a9ecdebfd?w=800&q=80',
        },
        {
            'name': 'Junior Suite',
            'description': 'A perfect blend of comfort and style — separate living area, a marble bathroom with rainfall shower, and premium amenities throughout.',
            'price': '₹22,000',
            'size': '70 sqm',
            'image': 'https://images.unsplash.com/photo-1560185893-a55cbc8c57e8?w=800&q=80',
        },
    ]
    return render(request, 'hotel/rooms.html', {'rooms': rooms_data})


# ===== DINING =====
def dining(request):
    return render(request, 'hotel/dining.html')


# ===== SPA =====
def spa(request):
    return render(request, 'hotel/spa.html')


# ===== GALLERY =====
def gallery(request):
    images = [
        {'url': 'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=800&q=80', 'caption': 'The Grand Lobby'},
        {'url': 'https://images.unsplash.com/photo-1582719508461-905c673771fd?w=800&q=80', 'caption': 'Royal Suite'},
        {'url': 'https://images.unsplash.com/photo-1414235077428-338989a2e8c0?w=800&q=80', 'caption': 'Fine Dining'},
        {'url': 'https://images.unsplash.com/photo-1544161515-4ab6ce6db874?w=800&q=80', 'caption': 'Spa & Wellness'},
        {'url': 'https://images.unsplash.com/photo-1571896349842-33c89424de2d?w=800&q=80', 'caption': 'Pool Deck'},
        {'url': 'https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?w=800&q=80', 'caption': 'Banquet Hall'},
        {'url': 'https://images.unsplash.com/photo-1540541338287-41700207dee6?w=800&q=80', 'caption': 'Garden View'},
        {'url': 'https://images.unsplash.com/photo-1455587734955-081b22074882?w=800&q=80', 'caption': 'Bar & Lounge'},
        {'url': 'https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?w=800&q=80', 'caption': 'Infinity Pool'},
        {'url': 'https://images.unsplash.com/photo-1578683010236-d716f9a3f461?w=800&q=80', 'caption': 'Penthouse View'},
        {'url': 'https://images.unsplash.com/photo-1561501900-3701fa6a0864?w=800&q=80', 'caption': 'Heritage Corridor'},
        {'url': 'https://images.unsplash.com/photo-1602002418082-dd4a5f3b4a7c?w=800&q=80', 'caption': 'Luxury Bathroom'},
    ]
    return render(request, 'hotel/gallery.html', {'images': images})


# ===== LOCATIONS =====
def locations(request):
    locations_data = [
        {'state': 'Bihar',          'city': 'Patna',       'hotel': 'ITC Royal Bihar',       'status': 'Flagship'},
        {'state': 'West Bengal',    'city': 'Kolkata',     'hotel': 'ITC Royal Bengal',      'status': 'Open'},
        {'state': 'Maharashtra',    'city': 'Mumbai',      'hotel': 'ITC Grand Central',     'status': 'Open'},
        {'state': 'Karnataka',      'city': 'Bangalore',   'hotel': 'ITC Gardenia',          'status': 'Open'},
        {'state': 'Tamil Nadu',     'city': 'Chennai',     'hotel': 'ITC Grand Chola',       'status': 'Open'},
        {'state': 'Delhi',          'city': 'New Delhi',   'hotel': 'ITC Maurya',            'status': 'Open'},
        {'state': 'Telangana',      'city': 'Hyderabad',   'hotel': 'ITC Kohenur',           'status': 'Open'},
        {'state': 'Rajasthan',      'city': 'Jaipur',      'hotel': 'ITC Rajputana',         'status': 'Open'},
        {'state': 'Punjab',         'city': 'Chandigarh',  'hotel': 'ITC Welcome Hotel',     'status': 'Open'},
        {'state': 'Gujarat',        'city': 'Ahmedabad',   'hotel': 'ITC Narmada',           'status': 'Open'},
        {'state': 'Uttar Pradesh',  'city': 'Agra',        'hotel': 'ITC Mughal',            'status': 'Open'},
        {'state': 'Goa',            'city': 'Panaji',      'hotel': 'ITC Grand Goa',         'status': 'Open'},
        {'state': 'Kerala',         'city': 'Kochi',       'hotel': 'ITC Welcome Kovalam',   'status': 'Open'},
        {'state': 'Odisha',         'city': 'Bhubaneswar', 'hotel': 'ITC Welcome Hotel',     'status': 'Open'},
        {'state': 'Madhya Pradesh', 'city': 'Bhopal',      'hotel': 'ITC Welcome Hotel',     'status': 'Coming Soon'},
        {'state': 'Jharkhand',      'city': 'Ranchi',      'hotel': 'ITC Welcome Hotel',     'status': 'Coming Soon'},
    ]
    return render(request, 'hotel/locations.html', {'locations': locations_data})


# ===== CONTACT =====
def contact(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name  = request.POST.get('last_name', '').strip()
        email      = request.POST.get('email', '').strip()
        phone      = request.POST.get('phone', '').strip()
        subject    = request.POST.get('subject', 'general').strip()
        message    = request.POST.get('message', '').strip()

        if first_name and email and message:
            try:
                from .models import ContactEnquiry
                # Map subject display value to choice key
                subject_map = {
                    'Room Reservation': 'reservation',
                    'Dining Reservation': 'dining',
                    'Spa Booking': 'spa',
                    'Wedding & Events': 'wedding',
                    'Corporate Enquiry': 'corporate',
                    'General Enquiry': 'general',
                }
                subject_key = subject_map.get(subject, 'general')
                ContactEnquiry.objects.create(
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    phone=phone,
                    subject=subject_key,
                    message=message,
                    status='new',
                )
            except Exception:
                pass
            return render(request, 'hotel/contact.html', {'success': True})

    return render(request, 'hotel/contact.html')


# ===== BOOK ROOM (AJAX) =====
def book_room(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            room_name  = data.get('room_name', '').strip()
            first_name = data.get('first_name', '').strip()
            last_name  = data.get('last_name', '').strip()
            email      = data.get('email', '').strip()
            phone      = data.get('phone', '').strip()
            check_in   = data.get('check_in', '').strip()
            check_out  = data.get('check_out', '').strip()

            if not all([first_name, last_name, email, phone, check_in, check_out, room_name]):
                return JsonResponse({'success': False, 'error': 'Sabhi fields required hain.'})

            from datetime import datetime
            check_in_date  = datetime.strptime(check_in, '%Y-%m-%d').date()
            check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()

            if check_out_date <= check_in_date:
                return JsonResponse({'success': False, 'error': 'Check-out date must be after check-in.'})

            from .models import Room, Booking
            room_obj = Room.objects.filter(name__icontains=room_name).first()

            if not room_obj:
                # Room DB mein nahi hai — ContactEnquiry mein save karo
                from .models import ContactEnquiry
                ContactEnquiry.objects.create(
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    phone=phone,
                    subject='reservation',
                    message=f'Room: {room_name}\nCheck-in: {check_in}\nCheck-out: {check_out}',
                    status='new'
                )
                import random, string
                ref = 'ITCENQ' + ''.join(random.choices(string.digits, k=6))
                return JsonResponse({'success': True, 'booking_reference': ref})

            booking = Booking(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
                room=room_obj,
                check_in_date=check_in_date,
                check_out_date=check_out_date,
                num_adults=1,
                status='pending',
            )
            booking.save()

            return JsonResponse({'success': True, 'booking_reference': booking.booking_reference})

        except json.JSONDecodeError:
            return JsonResponse({'success': False, 'error': 'Invalid data format.'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request.'})


# ===== LOCATION ENQUIRY (NEW) =====
def location_enquiry(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            first_name    = data.get('first_name', '').strip()
            last_name     = data.get('last_name', '').strip()
            email         = data.get('email', '').strip()
            phone         = data.get('phone', '').strip()
            enquiry_type  = data.get('enquiry_type', 'general').strip()
            hotel_name    = data.get('hotel_name', '').strip()
            city          = data.get('city', '').strip()
            state         = data.get('state', '').strip()
            check_in_str  = data.get('check_in', '').strip()
            check_out_str = data.get('check_out', '').strip()
            message       = data.get('message', '').strip()

            # Validation
            if not all([first_name, last_name, email, phone, enquiry_type, hotel_name]):
                return JsonResponse({'success': False, 'error': 'Required fields missing.'})

            from datetime import datetime
            check_in_date  = None
            check_out_date = None
            if check_in_str:
                check_in_date = datetime.strptime(check_in_str, '%Y-%m-%d').date()
            if check_out_str:
                check_out_date = datetime.strptime(check_out_str, '%Y-%m-%d').date()

            from .models import LocationEnquiry
            enquiry = LocationEnquiry.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
                enquiry_type=enquiry_type,
                hotel_name=hotel_name,
                city=city,
                state=state,
                check_in=check_in_date,
                check_out=check_out_date,
                message=message,
                status='new',
            )

            return JsonResponse({
                'success': True,
                'id': enquiry.id,
                'message': f'Enquiry saved for {hotel_name}, {city}.'
            })

        except json.JSONDecodeError:
            return JsonResponse({'success': False, 'error': 'Invalid JSON format.'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method.'})


# ===== CHATBOT =====
def chatbot(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_message = data.get('message', '').lower().strip()

        responses = {
            'book':      'Aap hamare Rooms & Suites page par jakar koi bhi room book kar sakte hain. "Book Now" button click karein!',
            'booking':   'Booking ke liye Rooms page visit karein ya humse +91 7859076181 par contact karein.',
            'reserve':   'Room reserve karne ke liye Rooms & Suites page par jayein aur apni pasandida room chunein.',
            'check in':  'Check-in time 2:00 PM hai.',
            'check out': 'Check-out time 12:00 PM (noon) hai.',
            'checkin':   'Check-in time 2:00 PM hai.',
            'checkout':  'Check-out time 12:00 PM (noon) hai.',
            'room':      'Hamare paas Royal Suite (₹45,000), Presidential Suite (₹85,000), Luxury King (₹18,000), Heritage Deluxe (₹12,000), Garden View Suite (₹32,000) aur Junior Suite (₹22,000) available hain.',
            'suite':     'Hamare suite options: Royal Suite ₹45,000/night, Presidential Suite ₹85,000/night, Garden View Suite ₹32,000/night, Junior Suite ₹22,000/night.',
            'price':     'Rooms ₹12,000 se shuru hokar ₹85,000/night tak available hain. Presidential Suite hamaari sabse premium accommodation hai.',
            'rate':      'Hamare room rates ₹12,000 se ₹85,000 per night hain. Kaunsi room ke baare mein jaanna chahte hain?',
            'dining':    'ITC Royal Bihar mein multiple dining venues hain — fine dining, rooftop bar, café aur poolside dining. Dinner 7 PM se 11 PM tak available hai.',
            'restaurant':'Hamare restaurant mein authentic Bihari cuisine se lekar continental dishes tak sab milta hai. Reservation ke liye call karein.',
            'food':      'Hamare award-winning chefs Bihari, Indian aur international cuisine serve karte hain.',
            'breakfast': 'Breakfast 7:00 AM se 10:30 AM tak serve hota hai.',
            'spa':       'Kaya Kalp Royal Spa mein Ayurvedic treatments, massages, facials aur couple treatments available hain. Prices ₹9,500 se shuru hoti hain.',
            'massage':   'Hamare expert therapists Swedish, deep tissue aur Ayurvedic massages offer karte hain. Booking ke liye front desk se contact karein.',
            'ayurvedic': 'Hamare Ayurvedic treatments ancient Indian healing traditions par based hain. Duration 60 min se 3 hours tak hai.',
            'pool':      'Hamaara infinity pool rooftop par hai aur subah 6 AM se raat 10 PM tak open rehta hai.',
            'swimming':  'Infinity pool available hai — 6 AM to 10 PM. Pool towels complimentary hain.',
            'location':  'Hum Bikram, Patna, Bihar — 804 452, India mein sthit hain. Hamare 16 locations across India hain!',
            'address':   'Hamaara address hai: Bikram, Patna, Bihar — 804 452, India.',
            'patna':     'Haan, hum Patna ke Bikram area mein hain. Airport se approximately 45 minutes ki doori par.',
            'contact':   'Hum se contact karein:\n📞 +91 7859076181\n📧 ankitkumarbkm2021@gmail.com',
            'phone':     'Hamaara phone number hai: +91 7859076181',
            'email':     'Hamaari email hai: ankitkumarbkm2021@gmail.com',
            'wifi':      'Complimentary high-speed WiFi hotel mein har jagah available hai.',
            'internet':  'Free high-speed WiFi sabhi rooms aur common areas mein available hai.',
            'parking':   'Complimentary valet parking available hai sabhi guests ke liye.',
            'wedding':   'ITC Royal Bihar grand weddings ke liye perfect venue hai. Humara banquet hall 500+ guests accommodate kar sakta hai.',
            'event':     'Corporate events, weddings, gala dinners ke liye hum se contact karein. Dedicated events team available hai.',
            'banquet':   'Hamaara grand banquet hall 500 se zyada guests ke liye available hai. Catering aur decoration services bhi milti hain.',
            'hello':     'Namaste! 🙏 ITC Royal Bihar mein aapka swagat hai. Main aapki kaise sahayata kar sakta hoon?',
            'hi':        'Namaste! 🙏 Main aapki kaise madad kar sakta hoon?',
            'namaste':   'Namaste! 🙏 ITC Royal Bihar mein aapka swagat hai. Kya main aapki koi sahayata kar sakta hoon?',
            'hey':       'Hello! ITC Royal Bihar mein aapka swagat hai. Kaise help kar sakta hoon?',
            'thank':     'Shukriya! Aapki seva karna humara saubhagya hai. Koi aur sawaal ho toh zaroor poochein! 🙏',
            'thanks':    'Bahut shukriya! Koi aur help chahiye toh batayein. 🙏',
            'bye':       'Alvida! ITC Royal Bihar mein aapka intezaar rahega. Shubh yatra! 🙏',
        }

        reply = None
        for keyword, response in responses.items():
            if keyword in user_message:
                reply = response
                break

        if not reply:
            reply = 'Maafi chahta hoon, mujhe samajh nahi aaya. Kripya in topics ke baare mein poochein: rooms, booking, dining, spa, pool, location, contact, parking, wifi, wedding. Ya seedha call karein: +91 7859076181'

        return JsonResponse({'reply': reply})

    return JsonResponse({'reply': 'Invalid request'})
