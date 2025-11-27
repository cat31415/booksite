from django.db import models
from django.urls import reverse


class CompanyInfo(models.Model):
    headline = models.CharField(max_length=150, default="Обменивайтесь любимыми книгами.")
    subheadline = models.TextField(
        default="Прототип сообщества, где читатели встречаются, чтобы делиться историями."
    )
    hero_keywords = models.CharField(
        max_length=250, default="sci-fi,романы,нон-фикшн,книги в подарок"
    )
    stat_books = models.CharField(max_length=50, default="10")
    stat_roles = models.CharField(max_length=50, default="4")
    stat_minutes = models.CharField(max_length=50, default="2 мин")
    contact_email = models.EmailField(default="team@bookloop.example.com")
    contact_phone = models.CharField(max_length=50, default="+7 (495) 101-70-24")
    contact_telegram = models.CharField(max_length=100, default="@bookloop_support")
    contact_address = models.CharField(max_length=255, default="Москва, Берсеневская наб., 6с3")
    contact_hours = models.CharField(max_length=120, default="Пн-Пт 10:00 — 19:00")

    class Meta:
        verbose_name = "Информация о компании"
        verbose_name_plural = "Информация о компании"

    def __str__(self) -> str:
        return "Информация о компании"

    def keywords_list(self):
        return [word.strip() for word in self.hero_keywords.split(",") if word.strip()]


class FeatureCard(models.Model):
    icon = models.CharField(max_length=10, default="📚")
    title = models.CharField(max_length=120)
    text = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name = "Преимущество"
        verbose_name_plural = "Преимущества"

    def __str__(self) -> str:
        return self.title


class Book(models.Model):
    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=120)
    description = models.TextField()
    tags = models.CharField(max_length=255, help_text="Указывайте через запятую")
    condition = models.CharField(max_length=80, default="Хорошее")
    city = models.CharField(max_length=80, default="Москва")
    owner_name = models.CharField(max_length=120, blank=True)
    owner_email = models.EmailField(blank=True)
    owner_phone = models.CharField(max_length=80, blank=True)
    cover_pattern = models.CharField(
        max_length=200,
        default="linear-gradient(135deg, #f7c873 0%, #f57b51 100%)",
        help_text="CSS-значение background для обложки",
    )
    is_owned = models.BooleanField(default=False, verbose_name="В моих книгах")
    is_wishlist = models.BooleanField(default=False, verbose_name="Хочу прочитать")

    class Meta:
        ordering = ["title"]
        verbose_name = "Книга"
        verbose_name_plural = "Книги"

    def __str__(self) -> str:
        return self.title

    def tag_list(self):
        return [tag.strip() for tag in self.tags.split(",") if tag.strip()]

    def get_absolute_url(self):
        return reverse("library:book_detail", kwargs={"slug": self.slug})


class TeamMember(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    focus = models.CharField(max_length=200)
    photo = models.ImageField(upload_to="team/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name = "Участник команды"
        verbose_name_plural = "Команда"

    def __str__(self) -> str:
        return self.name
