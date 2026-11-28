# დავალება 6 - კავშირები shell-ში

```
python manage.py shell
```

```python
>>> from movies.models import Movie, Director, Genre
>>> mimino = Movie.objects.get(slug="mimino")

>>> mimino.director
<Director: გიორგი დანელია>

>>> mimino.director.name
'გიორგი დანელია'

>>> mimino.genres.all()
<QuerySet [<Genre: დრამა>, <Genre: კომედია>]>

>>> mimino.cast.all()
<QuerySet [<Actor: ვახტანგ კიკაბიძე>, <Actor: ფრუნზიკ მკრტჩიანი>]>

>>> for role in mimino.roles.all():
...     print(role.actor.name, "→", role.character_name)
...
ვახტანგ კიკაბიძე → ვალიკო მიზანდარი
ფრუნზიკ მკრტჩიანი → რუბიკ ხაჩიკიანი

>>> mimino.box_office.tickets_sold
24500000
```

```python
>>> abuladze = Director.objects.get(name="თენგიზ აბულაძე")
>>> abuladze.movies.all()
<QuerySet [<Movie: მონანიება (1984)>, <Movie: ნატვრის ხე (1976)>]>

>>> abuladze.movies.count()
2
```

```python
>>> drama = Genre.objects.get(name="დრამა")
>>> drama.movies.count()
4
```

```python
>>> pirosmani = Movie.objects.get(slug="pirosmani")
>>> pirosmani.box_office
Traceback (most recent call last):
  ...
movies.models.Movie.box_office.RelatedObjectDoesNotExist: Movie has no box_office.
```

## შემოწმება

**რატომ ჯერ მონანიება და მერე ნატვრის ხე?**
Movie-ს Meta-ში წერია `ordering = ["-release_year"]`. ეს დალაგება `abuladze.movies`-საც ეხება, ამიტომ ჯერ ახალი ფილმი მოდის: მონანიება (1984), მერე ნატვრის ხე (1976).

**drama.movies.count() = 4**
ოთხივე ფილმს დრამა აქვს მიბმული.

**ბოლო ხაზის შეცდომა**
`RelatedObjectDoesNotExist` ამოაგდო, რადგან ფიროსმანს BoxOffice ჩანაწერი არ აქვს. `box_office` OneToOne-ის უკუ მხარეა და ერთ ობიექტს აბრუნებს, ამიტომ თუ ობიექტი არ არსებობს, დასაბრუნებელი არაფერია და შეცდომა ვარდება (ეს `DoesNotExist`-ის ქვეკლასია).
`abuladze.movies` კი ForeignKey-ის უკუ მხარეა, ანუ manager და QuerySet-ს აბრუნებს. ფილმები რომც არ ჰქონდეს, უბრალოდ ცარიელი `<QuerySet []>` დაბრუნდებოდა და შეცდომა არ იქნებოდა.
