from django.db.models import Sum
from django.utils import timezone
from .models import InventoryRecord, MaterialType, WineProduct, StockAlert

def calculate_current_stock(material_id):
    """Calculate current stock for a material"""
    positive_records = InventoryRecord.objects.filter(
        material_id=material_id,
        quantity__gt=0
    ).aggregate(Sum('quantity'))['quantity__sum'] or 0
    
    negative_records = InventoryRecord.objects.filter(
        material_id=material_id,
        quantity__lt=0
    ).aggregate(Sum('quantity'))['quantity__sum'] or 0
    
    return positive_records + negative_records

def generate_stock_alerts():
    """Generate stock alerts for low inventory"""
    # Get all materials
    materials = MaterialType.objects.all()
    
    # Clear unresolved material alerts
    StockAlert.objects.filter(
        material__isnull=False,
        resolved=False
    ).delete()
    
    for material in materials:
        current_stock = calculate_current_stock(material.id)
        
        # Define thresholds (in real app, these would be configurable)
        if current_stock < 10:  # Critical threshold
            alert, created = StockAlert.objects.get_or_create(
                material=material,
                resolved=False,
                defaults={
                    'message': f"Critical stock level for {material.name}: {current_stock} {material.unit}",
                    'severity': 'critical'
                }
            )
        elif current_stock < 25:  # Low threshold
            alert, created = StockAlert.objects.get_or_create(
                material=material,
                resolved=False,
                defaults={
                    'message': f"Low stock level for {material.name}: {current_stock} {material.unit}",
                    'severity': 'low'
                }
            )
    
    # Generate alerts for wine products
    wine_products = WineProduct.objects.filter(quantity_bottles__lt=50)
    
    # Clear unresolved wine alerts
    StockAlert.objects.filter(
        wine_product__isnull=False,
        resolved=False
    ).delete()
    
    for product in wine_products:
        alert, created = StockAlert.objects.get_or_create(
            wine_product=product,
            resolved=False,
            defaults={
                'message': f"Low stock for {product.name} {product.vintage}: {product.quantity_bottles} bottles",
                'severity': 'low' if product.quantity_bottles >= 20 else 'critical'
            }
        )

def predict_inventory_needs(material_id, forecast_period=30):
    """Predict inventory needs (placeholder for ML implementation)"""
    # In a real implementation, this would use time series forecasting
    current_stock = calculate_current_stock(material_id)
    
    # Placeholder: Assume daily usage based on historical data
    # This would be replaced with an actual ML model
    daily_usage = 2.5  # This would come from historical analysis
    
    days_remaining = current_stock / daily_usage if daily_usage > 0 else float('inf')
    
    return {
        "material_id": material_id,
        "current_stock": current_stock,
        "daily_usage": daily_usage,
        "days_remaining": days_remaining,
        "reorder_needed": days_remaining < forecast_period,
        "recommended_order": max(0, (forecast_period - days_remaining) * daily_usage)
    }