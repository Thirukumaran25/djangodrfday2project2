from django.db.models import fields
from datetime import date

class BookAgeField(fields.IntegerField):
    def get_prep_value(self, value):
        return value

    def to_python(self, value):
        if value is None:
            return None
        current_year = date.today().year
        return current_year - value