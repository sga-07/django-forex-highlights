# forex_highlights/templatetags/custom_filters.py

from django import template

register = template.Library()

@register.filter
def currency_code(value):
    return value[3:]