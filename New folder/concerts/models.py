from django.db import models


class Venue(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    capacity = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Artist(models.Model):
    class Genre(models.TextChoices):
        ROCK = "rock", "როკი"
        JAZZ = "jazz", "ჯაზი"
        POP = "pop", "პოპი"
        FOLK = "folk", "ფოლკი"
        ELECTRONIC = "electronic", "ელექტრონული"

    name = models.CharField(max_length=100)
    genre = models.CharField(max_length=20, choices=Genre.choices)

    def __str__(self):
        return self.name


class Concert(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    venue = models.ForeignKey(Venue, on_delete=models.PROTECT, related_name="concerts")
    artists = models.ManyToManyField(Artist, related_name="concerts")
    date = models.DateField()
    ticket_price = models.PositiveIntegerField()  # ლარი
    tickets_sold = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["date"]

    def __str__(self):
        return self.title
