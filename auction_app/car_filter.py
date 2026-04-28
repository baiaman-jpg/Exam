from django_filters import rest_framework as filters
from .models import Car
from .models import Auction

class CarFilter(filters.FilterSet):
    min_price = filters.NumberFilter(field_name="price", lookup_expr='gte')
    max_price = filters.NumberFilter(field_name="price", lookup_expr='lte')

    class Meta:
        model = Car
        fields = ['brand', 'model', 'year']


class AuctionFilter(filters.FilterSet):
    class Meta:
        model = Auction
        fields = ['status']
