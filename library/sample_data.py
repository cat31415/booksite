from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Book:
    slug: str
    title: str
    author: str
    description: str
    tags: List[str]
    condition: str
    city: str
    owner_name: str
    owner_email: str
    owner_phone: str
    cover_color: str
    cover_pattern: str


BOOKS: List[Book] = [
    Book(
        slug="paper-towns",
        title="Paper Towns",
        author="John Green",
        description=(
            "Дорожное приключение про поиск пропавшей подруги, одиночество и взросление. "
            "Отлично подойдёт тем, кто любит эмоциональные подростковые романы."
        ),
        tags=["роман", "подростковое", "дружба"],
        condition="Отличное",
        city="Москва",
        owner_name="Марина Власова",
        owner_email="marina.reads@example.com",
        owner_phone="+7 (926) 100-22-45",
        cover_color="#f7c873",
        cover_pattern="linear-gradient(135deg, #f7c873 0%, #f57b51 100%)",
    ),
    Book(
        slug="the-ocean",
        title="The Ocean at the End of the Lane",
        author="Neil Gaiman",
        description=(
            "Сказка для взрослых про волшебство, память и силу детства. "
            "Небольшая, но атмосферная история с мистическим оттенком."
        ),
        tags=["фэнтези", "мистика", "современное"],
        condition="Очень хорошее",
        city="Санкт-Петербург",
        owner_name="Олег Белов",
        owner_email="oleg.fantasy@example.com",
        owner_phone="+7 (901) 330-19-04",
        cover_color="#8fd6e1",
        cover_pattern="linear-gradient(135deg, #8fd6e1 0%, #256eff 100%)",
    ),
    Book(
        slug="seven-husbands",
        title="The Seven Husbands of Evelyn Hugo",
        author="Taylor Jenkins Reid",
        description=(
            "Голливудская драма о цене славы и поиске себя. "
            "Структурирована как интервью с легендой золотого века кино."
        ),
        tags=["драма", "история", "бестселлер"],
        condition="Хорошее",
        city="Екатеринбург",
        owner_name="Алия Камалова",
        owner_email="aliya.story@example.com",
        owner_phone="+7 (922) 557-60-12",
        cover_color="#f4cde2",
        cover_pattern="linear-gradient(135deg, #f4cde2 0%, #c777b9 100%)",
    ),
    Book(
        slug="atomic-habits",
        title="Atomic Habits",
        author="James Clear",
        description=(
            "Практическая книга о создании полезных привычек и разрушении плохих "
            "через маленькие системные шаги."
        ),
        tags=["нон-фикшн", "психология", "саморазвитие"],
        condition="Как новая",
        city="Казань",
        owner_name="Ильяс Латыпов",
        owner_email="ilyas.growth@example.com",
        owner_phone="+7 (987) 345-09-77",
        cover_color="#a9f5bc",
        cover_pattern="linear-gradient(135deg, #a9f5bc 0%, #1cb978 100%)",
    ),
    Book(
        slug="project-hail-mary",
        title="Project Hail Mary",
        author="Andy Weir",
        description=(
            "Научно-фантастическая история про учителя, который просыпается один "
            "на космическом корабле и должен спасти человечество."
        ),
        tags=["sci-fi", "приключения", "бестселлер"],
        condition="Отличное",
        city="Новосибирск",
        owner_name="Глеб Мельников",
        owner_email="gleb.space@example.com",
        owner_phone="+7 (913) 800-64-22",
        cover_color="#ffe29f",
        cover_pattern="linear-gradient(135deg, #ffe29f 0%, #ffa99f 48%, #ff719a 100%)",
    ),
    Book(
        slug="educated",
        title="Educated",
        author="Tara Westover",
        description=(
            "Мемуары девушки, выросшей в религиозной семье мормонов, "
            "которая поступила в Кембридж, несмотря на запреты."
        ),
        tags=["мемуары", "нон-фикшн", "драма"],
        condition="Хорошее",
        city="Нижний Новгород",
        owner_name="Екатерина Волкова",
        owner_email="ekaterina.memoir@example.com",
        owner_phone="+7 (910) 456-88-10",
        cover_color="#d4fc79",
        cover_pattern="linear-gradient(135deg, #d4fc79 0%, #96e6a1 100%)",
    ),
    Book(
        slug="dune",
        title="Dune",
        author="Frank Herbert",
        description=(
            "Классическая вселенная космической саги о власти, ресурсах и судьбе "
            "молодого наследника осадного мира Арракис."
        ),
        tags=["sci-fi", "классика", "эпик"],
        condition="Хорошее",
        city="Пермь",
        owner_name="Даниил Коренев",
        owner_email="daniel.arrakis@example.com",
        owner_phone="+7 (342) 660-91-77",
        cover_color="#f5d020",
        cover_pattern="linear-gradient(135deg, #f5d020 0%, #f53803 100%)",
    ),
    Book(
        slug="midnight-library",
        title="The Midnight Library",
        author="Matt Haig",
        description=(
            "Философская притча про альтернативные жизни, сожаления и поиски смысла. "
            "Лёгкий, но тёплый роман."
        ),
        tags=["роман", "философия", "современное"],
        condition="Как новая",
        city="Самара",
        owner_name="Вероника Селезнёва",
        owner_email="veronica.haig@example.com",
        owner_phone="+7 (927) 501-33-19",
        cover_color="#a18cd1",
        cover_pattern="linear-gradient(135deg, #a18cd1 0%, #fbc2eb 100%)",
    ),
    Book(
        slug="martian",
        title="The Martian",
        author="Andy Weir",
        description=(
            "История о выживании на Марсе, где инженер Марк Уотни использует смекалку "
            "и ботанику, чтобы дождаться спасения."
        ),
        tags=["sci-fi", "приключения", "наука"],
        condition="Отличное",
        city="Калининград",
        owner_name="Владимир Девятов",
        owner_email="vladimir.martian@example.com",
        owner_phone="+7 (911) 570-44-03",
        cover_color="#ff9a9e",
        cover_pattern="linear-gradient(135deg, #ff9a9e 0%, #fad0c4 100%)",
    ),
    Book(
        slug="normal-people",
        title="Normal People",
        author="Sally Rooney",
        description=(
            "Современный роман о сложных отношениях двух людей, которые помогают "
            "и ранят друг друга, взрослея."
        ),
        tags=["роман", "драма", "современное"],
        condition="Хорошее",
        city="Краснодар",
        owner_name="Юлия Морозова",
        owner_email="yulia.rooney@example.com",
        owner_phone="+7 (918) 220-17-75",
        cover_color="#f6d365",
        cover_pattern="linear-gradient(135deg, #f6d365 0%, #fda085 100%)",
    ),
]

MY_BOOK_SLUGS = {"atomic-habits", "project-hail-mary", "midnight-library", "normal-people"}


def search_books(keyword: str) -> List[Book]:
    """Return books containing the keyword in title, author or tags."""
    keyword_lower = keyword.lower().strip()
    if not keyword_lower:
        return []

    return [
        book
        for book in BOOKS
        if keyword_lower in book.title.lower()
        or keyword_lower in book.author.lower()
        or any(keyword_lower in tag.lower() for tag in book.tags)
    ]


def get_book(slug: str) -> Book | None:
    return next((book for book in BOOKS if book.slug == slug), None)
