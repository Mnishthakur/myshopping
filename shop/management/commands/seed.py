from django.core.management.base import BaseCommand
from shop.models import Category, Product


class Command(BaseCommand):
    help = 'Seed database with sample products'

    def handle(self, *args, **options):
        categories = {
            'Electronics': [
                ('Wireless Headphones', 'wireless-headphones', 'Premium noise-cancelling wireless headphones with 30-hour battery life.', 79.99, 25),
                ('Smart Watch', 'smart-watch', 'Fitness tracking smartwatch with heart rate monitor and GPS.', 199.99, 15),
                ('Bluetooth Speaker', 'bluetooth-speaker', 'Portable waterproof Bluetooth speaker with 360-degree sound.', 49.99, 40),
                ('USB-C Hub', 'usb-c-hub', '7-in-1 USB-C hub with HDMI, USB 3.0, and SD card reader.', 34.99, 30),
            ],
            'Clothing': [
                ('Classic T-Shirt', 'classic-t-shirt', '100% organic cotton crew neck t-shirt. Available in multiple colors.', 24.99, 100),
                ('Denim Jacket', 'denim-jacket', 'Vintage wash denim jacket with button closure.', 89.99, 20),
                ('Running Shoes', 'running-shoes', 'Lightweight running shoes with responsive cushioning.', 119.99, 35),
                ('Wool Beanie', 'wool-beanie', 'Soft merino wool beanie for cold weather.', 19.99, 60),
            ],
            'Books': [
                ('Python Crash Course', 'python-crash-course', 'A hands-on, project-based introduction to Python programming.', 39.99, 50),
                ('Django for Beginners', 'django-for-beginners', 'Build websites with Python and Django from scratch.', 34.99, 45),
                ('Clean Code', 'clean-code', 'A handbook of agile software craftsmanship.', 29.99, 30),
            ],
            'Home & Garden': [
                ('Desk Lamp', 'desk-lamp', 'Adjustable LED desk lamp with 5 brightness levels.', 44.99, 25),
                ('Plant Pot Set', 'plant-pot-set', 'Set of 3 ceramic plant pots in assorted sizes.', 29.99, 40),
                ('Throw Blanket', 'throw-blanket', 'Soft fleece throw blanket, 50x60 inches.', 34.99, 35),
            ],
        }

        for cat_name, products in categories.items():
            category, _ = Category.objects.get_or_create(
                name=cat_name,
                slug=cat_name.lower().replace(' & ', '-').replace(' ', '-'),
            )
            for name, slug, desc, price, stock in products:
                Product.objects.get_or_create(
                    slug=slug,
                    defaults={
                        'category': category,
                        'name': name,
                        'description': desc,
                        'price': price,
                        'stock': stock,
                    },
                )

        self.stdout.write(self.style.SUCCESS('Successfully seeded database!'))
