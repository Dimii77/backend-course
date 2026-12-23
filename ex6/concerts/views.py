from django.db.models import F, Q
from django.shortcuts import get_object_or_404

from .helpers import MENU, page, render_concert, render_concerts, render_venues
from .models import Artist, Concert, Venue


def concerts_qs():
    """კონცერტები venue-თი (JOIN) და artists-ით (+1 query). ფუნქციაა, რომ cache არ დარჩეს."""
    return Concert.objects.select_related("venue").prefetch_related("artists")


def menu(request):
    """მენიუ: მზადაა, აქ არაფერი შეცვალო."""
    links = "".join(f"<li><a href='/concerts/{url}'>{text}</a></li>" for url, text in MENU)
    return page("🎵 კონცერტები", f"<ul>{links}</ul>")


# 1. ყველა კონცერტი: მაქსიმუმ 2 query
def all_concerts(request):
    concerts = concerts_qs()
    return render_concerts("ყველა კონცერტი", concerts)


# 2. ერთი კონცერტი slug-ით: 404 არარსებულზე, მაქსიმუმ 2 query
def concert_detail(request, slug):
    concert = get_object_or_404(concerts_qs(), slug=slug)
    return render_concert(concert)


# 3. ბილეთი 30 ლარი ან ნაკლები
def cheap(request):
    concerts = concerts_qs().filter(ticket_price__lte=30)
    return render_concerts("იაფი ბილეთები", concerts)


# 4. 2026 წლის ზაფხული: 1 ივნისიდან 31 აგვისტომდე
def summer(request):
    concerts = concerts_qs().filter(date__range=("2026-06-01", "2026-08-31"))
    return render_concerts("ზაფხული 2026", concerts)


# 5. თბილისში ან ბილეთი 25 ლარი ან ნაკლები
def tbilisi_or_cheap(request):
    concerts = concerts_qs().filter(Q(venue__city="თბილისი") | Q(ticket_price__lte=25))
    return render_concerts("თბილისი ან იაფი", concerts)


# 6. ჯაზის შემსრულებელი და არა თბილისში
def jazz_outside_tbilisi(request):
    concerts = concerts_qs().filter(Q(artists__genre=Artist.Genre.JAZZ) & ~Q(venue__city="თბილისი")).distinct()
    return render_concerts("ჯაზი თბილისის გარეთ", concerts)


# 7. ძებნა: /concerts/search/?q=ჯაზ
#    სათაურში, შემსრულებლის სახელში ან დარბაზის სახელში
def search(request):
    q = request.GET.get("q", "")
    concerts = concerts_qs().filter(Q(title__icontains=q) | Q(artists__name__icontains=q) | Q(venue__name__icontains=q)).distinct()
    return render_concerts(f"ძებნა: {q}", concerts)


# 8. გაყიდულია: გაყიდული ბილეთები >= დარბაზის ადგილები
def sold_out(request):
    concerts = concerts_qs().filter(tickets_sold__gte=F("venue__capacity"))
    return render_concerts("გაყიდულია", concerts)


# 9. სამი ყველაზე შემოსავლიანი კონცერტი (revenue = ფასი × გაყიდული)
def top_revenue(request):
    concerts = concerts_qs().annotate(revenue=F("ticket_price") * F("tickets_sold")).order_by("-revenue")[:3]
    return render_concerts("ყველაზე შემოსავლიანი", concerts)


# 10. დარბაზები თავიანთი კონცერტებით: მაქსიმუმ 2 query
def venues(request):
    venues = Venue.objects.prefetch_related("concerts")
    return render_venues(venues)
