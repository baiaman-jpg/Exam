from django.contrib import admin
from .models import Car, Auction, Bid, Feedback


class BidInline(admin.TabularInline):
    model = Bid
    extra = 1


class AuctionInline(admin.TabularInline):
    model = Auction
    extra = 1


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "brand",
        "model",
        "year",
        "fuel_type",
        "transmission",
        "price",
        "seller",
    )

    search_fields = (
        "brand",
        "model",
        "seller__username",
    )

    ordering = ("-id",)

    inlines = [AuctionInline]


@admin.register(Auction)
class AuctionAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "car",
        "start_price",
        "min_price",
        "status",
        "start_time",
        "end_time",
    )

    search_fields = (
        "car__brand",
        "car__model",
    )

    ordering = ("-id",)

    inlines = [BidInline]


@admin.register(Bid)
class BidAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "auction",
        "buyer",
        "amount",
    )

    search_fields = (
        "buyer__username",
    )

    ordering = ("-id",)


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "seller",
        "buyer",
        "rating",
        "comment",
    )
    search_fields = (
        "seller__username",
        "buyer__username",
    )
    ordering = ("-id",)