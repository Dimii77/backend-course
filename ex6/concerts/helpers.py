from django.db import connection
from django.http import HttpResponse

MENU = [
    ("all/", "1. ყველა კონცერტი"),
    ("rock-night/", "2. ერთი კონცერტი"),
    ("cheap/", "3. იაფი ბილეთები"),
    ("summer/", "4. ზაფხული 2026"),
    ("tbilisi-or-cheap/", "5. თბილისი ან იაფი"),
    ("jazz-outside-tbilisi/", "6. ჯაზი თბილისის გარეთ"),
    ("search/?q=ჯაზ", "7. ძებნა"),
    ("sold-out/", "8. გაყიდულია"),
    ("top-revenue/", "9. ყველაზე შემოსავლიანი"),
    ("venues/", "10. დარბაზები"),
]

TODO = "<p>⚠️ ეს view ჯერ არ დაწერილა (TODO)</p>"


def page(title, body):
    """ყველა გვერდის საერთო ჩარჩო. ბოლოში აჩვენებს, რამდენი SQL query შესრულდა."""
    queries = len(connection.queries)  # მუშაობს მხოლოდ DEBUG = True-ზე
    return HttpResponse(
        f"<h1>{title}</h1>{body}"
        f"<hr><p>🔎 SQL query-ები ამ გვერდზე: <b>{queries}</b></p>"
        "<a href='/concerts/'>← მენიუ</a>"
    )


def concert_line(c):
    """ერთი კონცერტი ერთ ხაზზე: venue-ს და artists-ს აქ ვიყენებთ!"""
    artists = ", ".join(a.name for a in c.artists.all())
    line = (
        f"{c.date:%d.%m.%Y} · <a href='/concerts/{c.slug}/'>{c.title}</a>"
        f" · {c.venue.name} ({c.venue.city}) · {artists}"
        f" · {c.ticket_price} ₾ · {c.tickets_sold}/{c.venue.capacity}"
    )
    if hasattr(c, "revenue"):
        line += f" · შემოსავალი: <b>{c.revenue} ₾</b>"
    if hasattr(c, "free"):
        line += f" · თავისუფალი: <b>{c.free}</b>"
    return line


def render_concerts(title, concerts):
    """კონცერტების სია. concerts = QuerySet ან list."""
    if concerts is None:
        return page(title, TODO)
    concerts = list(concerts)  # query აქ სრულდება
    if not concerts:
        return page(title, "<p>ვერაფერი მოიძებნა</p>")
    items = "".join(f"<li>{concert_line(c)}</li>" for c in concerts)
    return page(f"{title} ({len(concerts)})", f"<ul>{items}</ul>")


def render_concert(c):
    """ერთი კონცერტის გვერდი."""
    if c is None:
        return page("კონცერტი", TODO)
    artists = "".join(f"<li>{a.name} ({a.get_genre_display()})</li>" for a in c.artists.all())
    return page(
        c.title,
        f"<p>თარიღი: {c.date:%d.%m.%Y}</p>"
        f"<p>სად: {c.venue.name}, {c.venue.city}</p>"
        f"<p>ბილეთი: {c.ticket_price} ₾ · გაყიდულია {c.tickets_sold} / {c.venue.capacity}</p>"
        f"<h3>შემსრულებლები</h3><ul>{artists}</ul>",
    )


def render_venues(venues):
    """დარბაზები და თითოეულის კონცერტები."""
    if venues is None:
        return page("დარბაზები", TODO)
    blocks = ""
    for v in venues:
        concerts = ", ".join(c.title for c in v.concerts.all()) or "კონცერტი არ არის"
        blocks += f"<li><b>{v.name}</b> ({v.city}, {v.capacity} ადგილი): {concerts}</li>"
    return page("დარბაზები", f"<ul>{blocks}</ul>")
