from django.contrib import admin
from .models import Product, Order, OrderItem

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock')
    prepopulated_fields = {"slug": ("name",)}
    list_filter = ('category',)

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    readonly_fields = ('product', 'quantity', 'price')
    extra = 0

class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'email', 'total_amount', 'paid', 'status', 'created_at')
    list_filter = ('status', 'paid', 'created_at')
    readonly_fields = ('total_amount',)
    inlines = [OrderItemInline]

    actions = ['mark_as_approved', 'mark_as_rejected']

    def mark_as_approved(self, request, queryset):
        updated = queryset.update(status='approved')
        self.message_user(request, f'{updated} order(s) were successfully marked as Approved.')
    mark_as_approved.short_description = 'Mark selected orders as Approved'

    def mark_as_rejected(self, request, queryset):
        updated = queryset.update(status='rejected')
        self.message_user(request, f'{updated} order(s) were successfully marked as Rejected.')
    mark_as_rejected.short_description = 'Mark selected orders as Rejected'

admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)
