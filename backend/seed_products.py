import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'drop_backend.settings')
django.setup()

from products.models import Product
from accounts.models import CustomUser

def seed():
    seller = CustomUser.objects.filter(email='rameesrami12@gmail.com').first()
    if not seller:
        print("Seller not found! Create a user first.")
        return

    products_data = [
        {
            "title": "Minimalist Oak Desk",
            "description": "A premium solid oak desk with integrated cable management and a sleek, minimalist design. Perfect for any modern workspace.",
            "price": 599.99,
            "image": "https://images.unsplash.com/photo-1518455027359-f3f8164ba6bd?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Ergonomic Mesh Chair",
            "description": "High-back ergonomic office chair with breathable mesh, lumbar support, and adjustable 4D armrests. Stay comfortable for hours.",
            "price": 349.50,
            "image": "https://images.unsplash.com/photo-1505797149-43b007662c11?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Mechanical Keypad Pro",
            "description": "Premium 65% mechanical keyboard with hot-swappable switches, PBT keycaps, and custom RGB lighting. Built for performance.",
            "price": 189.00,
            "image": "https://images.unsplash.com/photo-1511467687858-23d96c32e4ae?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Studio Monitor Speakers",
            "description": "Professional-grade active studio monitors with transparent sound reproduction. Ideal for music production and audiophiles.",
            "price": 420.00,
            "image": "https://images.unsplash.com/photo-1545454675-3531b543be5d?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Velvet Lounge Chair",
            "description": "Mid-century modern lounge chair upholstered in premium emerald green velvet with tapered gold legs. A statement piece.",
            "price": 750.00,
            "image": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Ceramic Table Lamp",
            "description": "Handcrafted ceramic table lamp with a linen shade. Provides warm, ambient lighting for any room.",
            "price": 85.00,
            "image": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Ultra-Wide Monitor 34\"",
            "description": "34-inch curved ultra-wide monitor with 144Hz refresh rate and HDR support. Ultimate immersion for work and play.",
            "price": 899.00,
            "image": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Solid Walnut Coffee Table",
            "description": "Hand-finished solid walnut coffee table with a natural live edge. Every piece is unique.",
            "price": 450.00,
            "image": "https://images.unsplash.com/photo-1533090161767-e6ffed986c88?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Noise Cancelling Headphones",
            "description": "Industry-leading noise cancellation with 30-hour battery life and touch controls. Experience pure sound.",
            "price": 299.00,
            "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Floating Bookshelf Set",
            "description": "Set of 3 minimalist floating shelves made from sustainable bamboo. Perfect for displaying your favorite books.",
            "price": 65.00,
            "image": "https://images.unsplash.com/photo-1594620302200-9a762244a156?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Smart Air Purifier",
            "description": "HEPA air purifier with smart sensors and mobile app control. Quiet and efficient for large rooms.",
            "price": 240.00,
            "image": "https://images.unsplash.com/photo-1585771724684-252702b64428?q=80&w=2000&auto=format&fit=crop"
        },
        {
            "title": "Leather Portfolio Case",
            "description": "Genuine top-grain leather portfolio for documents and a 13\" laptop. Professional and timeless.",
            "price": 120.00,
            "image": "https://images.unsplash.com/photo-1544816155-12df9643f363?q=80&w=2000&auto=format&fit=crop"
        }
    ]

    for data in products_data:
        # Check if product already exists to avoid duplicates
        if not Product.objects.filter(title=data['title']).exists():
            Product.objects.create(
                title=data['title'],
                description=data['description'],
                price=data['price'],
                image=data['image'],
                seller=seller
            )
            print(f"Created: {data['title']}")
        else:
            print(f"Skipped: {data['title']} (exists)")

if __name__ == "__main__":
    seed()
