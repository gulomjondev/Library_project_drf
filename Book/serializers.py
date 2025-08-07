from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = ('title','author','subtitle','isbn','price')

    def validate(self, data):
        print(data)
        return data