from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import Book, CompanyInfo, FeatureCard, TeamMember
from .sample_data import BOOKS, MY_BOOK_SLUGS

_FEATURE_CARDS_SEED = [
    {
        "icon": "🔄",
        "title": "Обмен без лишних приложений",
        "text": "Просто выберите книгу, свяжитесь с владельцем и договоритесь об обмене.",
        "order": 1,
    },
    {
        "icon": "💬",
        "title": "Живые люди",
        "text": "К каждому изданию добавлены контакты читателя — можно обсудить условия напрямую.",
        "order": 2,
    },
    {
        "icon": "📚",
        "title": "Атмосферный каталог",
        "text": "Подборка популярных романов, научпопа и фантастики для демонстрации возможностей.",
        "order": 3,
    },
]

_TEAM_SEED = [
    {
        "name": "Ева Коростылёва",
        "role": "Арт-лид / Дизайн",
        "focus": "визуальная система",
        "order": 1,
    },
    {
        "name": "Дамир Султанов",
        "role": "Продакт",
        "focus": "исследования и тестирование",
        "order": 2,
    },
    {
        "name": "Сергей Романов",
        "role": "Back-end",
        "focus": "интеграции и API",
        "order": 3,
    },
    {
        "name": "Юлия Старцева",
        "role": "Front-end",
        "focus": "прототип и UI",
        "order": 4,
    },
]


def _get_company() -> CompanyInfo:
    company = CompanyInfo.objects.first()
    if company is None:
        company = CompanyInfo.objects.create()
    return company


def _ensure_demo_content() -> None:
    if not Book.objects.exists():
        wishlist_added = 0
        for item in BOOKS:
            is_owned = item.slug in MY_BOOK_SLUGS
            is_wishlist = False
            if not is_owned and wishlist_added < 3:
                is_wishlist = True
                wishlist_added += 1
            Book.objects.update_or_create(
                slug=item.slug,
                defaults={
                    "title": item.title,
                    "author": item.author,
                    "description": item.description,
                    "tags": ", ".join(item.tags),
                    "condition": item.condition,
                    "city": item.city,
                    "owner_name": item.owner_name,
                    "owner_email": item.owner_email,
                    "owner_phone": item.owner_phone,
                    "cover_pattern": item.cover_pattern,
                    "is_owned": is_owned,
                    "is_wishlist": is_wishlist,
                },
            )
    if not FeatureCard.objects.exists():
        FeatureCard.objects.bulk_create(FeatureCard(**data) for data in _FEATURE_CARDS_SEED)
    if not TeamMember.objects.exists():
        TeamMember.objects.bulk_create(TeamMember(**data) for data in _TEAM_SEED)


def home(request: HttpRequest) -> HttpResponse:
    _ensure_demo_content()
    company = _get_company()
    featured_books = Book.objects.all()[:5]
    hero_keywords = company.keywords_list() if company else ["sci-fi", "романы", "нон-фикшн", "книги в подарок"]
    feature_cards = FeatureCard.objects.all()

    stats = {
        "books": company.stat_books if company else "10",
        "roles": company.stat_roles if company else "4",
        "minutes": company.stat_minutes if company else "2 мин",
    }

    context = {
        "featured_books": featured_books,
        "hero_keywords": hero_keywords,
        "feature_cards": feature_cards,
        "company": company,
        "stats": stats,
    }
    return render(request, "library/home.html", context)


def catalog(request: HttpRequest) -> HttpResponse:
    _ensure_demo_content()
    paginator = Paginator(Book.objects.all(), 6)
    page_number = request.GET.get("page", "1")
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "library/catalog.html",
        {
            "books": page_obj.object_list,
            "page_obj": page_obj,
            "paginator": paginator,
        },
    )


def book_detail(request: HttpRequest, slug: str) -> HttpResponse:
    _ensure_demo_content()
    book = get_object_or_404(Book, slug=slug)
    tag_query = Q()
    tags = book.tag_list()
    for tag in tags:
        tag_query |= Q(tags__icontains=tag)

    related = Book.objects.exclude(id=book.id)
    if tag_query:
        related = related.filter(tag_query)
    related = related[:6]

    return render(
        request,
        "library/book_detail.html",
        {
            "book": book,
            "related_books": related,
            "first_tag": tags[0] if tags else "",
        },
    )


def search(request: HttpRequest) -> HttpResponse:
    _ensure_demo_content()
    query = request.GET.get("q", "").strip()
    qs = Book.objects.all()
    if query:
        qs = qs.filter(
            Q(title__icontains=query)
            | Q(author__icontains=query)
            | Q(description__icontains=query)
            | Q(tags__icontains=query)
        )
    context = {
        "query": query,
        "results": qs,
        "keywords": ["sci-fi", "роман", "нон-фикшн", "приключения", "мистика"],
        "empty_state": "Начните с ключевых слов вроде «sci-fi» или «роман», чтобы увидеть демо-результат.",
    }
    return render(request, "library/search.html", context)


def my_books(request: HttpRequest) -> HttpResponse:
    _ensure_demo_content()
    owned = Book.objects.filter(is_owned=True)
    next_reads = Book.objects.filter(is_wishlist=True)
    active_mode = request.GET.get("mode", "exchange")
    if active_mode not in {"exchange", "wishlist"}:
        active_mode = "exchange"

    return render(
        request,
        "library/my_books.html",
        {
            "owned_books": owned,
            "next_reads": next_reads,
            "active_mode": active_mode,
        },
    )


def contacts(request: HttpRequest) -> HttpResponse:
    _ensure_demo_content()
    company = _get_company()
    team = TeamMember.objects.all()
    return render(
        request,
        "library/contacts.html",
        {"company": company, "team": team},
    )
