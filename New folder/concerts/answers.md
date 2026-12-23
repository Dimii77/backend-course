
#N+1

| ეტაპი | QuerySet | query-ები |
|---|---|---|
| ა | `Concert.objects.all()` | 17 (1 + 8 venue + 8 artists) |
| ბ | `+ select_related("venue")` | 9 (1 JOIN-ით + 8 artists) |
| გ | `+ prefetch_related("artists")` | 2 |

#1

`venue__city`-ში `__` კავშირზე გადასვლაა Concert-იდან ForeignKey-ით Venue-ზე გადავდივართ და მის `city` ველს ვფილტრავთ
`date__year`-ში `__` lookup/transform-ია: იმავე `date` ველიდან წელს ვიღებთ (`EXTRACT(year ...)`), სხვა ცხრილზე არ გადავდივართ.

#2
`filter()`-ში მძიმე ნიშნავს **AND**-ს: ყველა პირობა ერთად უნდა სრულდებოდეს. OR-ის დასაწერად საჭიროა `Q(a=...) | Q(b=...)`.

#3
ეს Python-ის წესია და არა Django-ს: პოზიციური არგუმენტი (`Q(...)`) keyword არგუმენტის (`ticket_price__lte=25`) შემდეგ ვერ დაიწერება. სწორია `filter(Q(venue__city="თბილისი"), ticket_price__lte=25)`: ჯერ Q, მერე keyword-ები.

#4

ბაზაში ხდება 

#5

5 შედეგი: `ჯაზ სტანდარტები` და `სტუდენტური საღამო` ორჯერ ჩანს.`ჯაზ სტანდარტები`-ს სათაური ემთხვევა, `სტუდენტური საღამო`-ს დარბაზი, ორივეს 2 შემსრულებელი ჰყავს, ასე რომ ორივე სტრიქონი გადის ფილტრს. `.distinct()` დუბლიკატებს აშორებს.

#6

`FieldError: Invalid field name(s)

#7
ForeignKey Concert-შია (Concert → Venue). Venue-დან Concert-ებზე (`venue.concerts`) უკუღმა მივდივართ და ეს „ერთი-ბევრთან“ კავშირია: ერთ დარბაზს ბევრი კონცერტი აქვს. `select_related` მხოლოდ „ერთი ობიექტის“ მიმართულებით მუშაობს, ამიტომ აქ `prefetch_related("concerts")` გვჭირდება: 1 query დარბაზებისთვის + 1 ყველა მათი კონცერტისთვის.
