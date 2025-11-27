from django.contrib import admin

from .models import Book, CompanyInfo, FeatureCard, TeamMember


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "city", "is_owned", "is_wishlist")
    list_filter = ("is_owned", "is_wishlist", "city")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "author", "tags")


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "focus", "order")
    list_editable = ("order",)


@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ("headline", "contact_email", "contact_phone")


@admin.register(FeatureCard)
class FeatureCardAdmin(admin.ModelAdmin):
    list_display = ("title", "icon", "order")
    list_editable = ("order",)
