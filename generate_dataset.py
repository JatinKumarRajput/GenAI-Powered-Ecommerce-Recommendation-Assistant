import random
import pandas as pd

# Categories & product types
categories = {
    "Shoes": [
        "Running Shoes", "Casual Sneakers", "Formal Shoes",
        "Sports Shoes", "Slip-On Shoes", "Training Shoes"
    ],
    "Clothing": [
        "Winter Jacket", "Hoodie", "T-Shirt",
        "Jeans", "Sweater", "Track Pants"
    ],
    "Electronics": [
        "Bluetooth Headphones", "Smartwatch",
        "Wireless Earbuds", "Power Bank",
        "Bluetooth Speaker", "Gaming Headset"
    ],
    "Accessories": [
        "Backpack", "Handbag", "Sunglasses",
        "Wallet", "Laptop Bag", "Belt"
    ]
}

# Rich descriptions (important for embeddings )
descriptions = [
    "High-quality and durable product designed for everyday use with comfort and style.",
    "Perfect for daily wear, offering comfort, durability, and modern design.",
    "Lightweight and comfortable, suitable for long hours of usage and travel.",
    "Premium build quality with excellent performance and stylish appearance.",
    "Affordable and budget-friendly option with great value for money.",
    "Ideal for casual outings, office use, and everyday activities.",
    "Designed with breathable material and superior comfort for extended use.",
    "Trendy and stylish product suitable for modern lifestyle and fashion.",
    "Perfect combination of performance, comfort, and durability.",
    "Best choice for users looking for quality within a reasonable price range."
]

colors = ["Black", "White", "Blue", "Grey", "Red", "Green"]
tags = [
    "for daily use", "for travel", "under budget", 
    "premium quality", "lightweight", "comfortable"
]

data = []

for i in range(1, 501):
    category = random.choice(list(categories.keys()))
    product_type = random.choice(categories[category])
    color = random.choice(colors)
    price = random.randint(500, 5000)

    name = f"{color} {product_type} {i}"

    description = (
        f"{random.choice(descriptions)} "
        f"{product_type.lower()} {color.lower()}, {random.choice(tags)}."
    )

    data.append([
        i,
        name,
        category,
        price,
        description
    ])

df = pd.DataFrame(data, columns=[
    "product_id", "name", "category", "price", "description"
])

df.to_csv("data/products.csv", index=False)

print("500-product dataset generated successfully!")