from django.contrib import admin
from .models import Dads_Series

class Dads_SeriesAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'data_serie', 'data_add')
    search_fields = ('titulo',)
    list_filter = ('data_serie', 'data_add')


admin.site.register(Dads_Series, Dads_SeriesAdmin)
