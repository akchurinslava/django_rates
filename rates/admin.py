from django.contrib import admin
from .models import Category, Rate


admin.site.site_header = "Rates Admin"
admin.site.site_title = "Rates"
admin.site.index_title = "Welcome to the Rates admin"

class RatesAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'category')


class RatesInline(admin.TabularInline):
    model = Rate
    exclude = ['created_at']
    extra = 1


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    fieldsets = [
        (None, {'fields': ['title']}),
        ('Dates', {
            'fields': ['created_at'],
            'classes': ['collapse']
        })
    ]
    inlines = [RatesInline]

admin.site.register(Category, CategoryAdmin)
admin.site.register(Rate, RatesAdmin)
