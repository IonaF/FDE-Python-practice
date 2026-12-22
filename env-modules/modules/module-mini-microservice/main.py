from register_customer import register_customer
from show_products import show_products
from add_to_cart import add_to_cart, calculate_total
from make_payment import make_payment

product_list = {
        "Laptop": 50000,
        "Mobile": 20000,
        "Headphones": 2000,
    }

def main():
    print("=== MINI E-COMMERCE APPLICATION ===")

    customer = register_customer("Veera")
    products = show_products(product_list)

    cart = []
    cart.append(add_to_cart(products, "Laptop", 1))
    cart.append(add_to_cart(products, "Headphones", 2))

    total = calculate_total(cart)
    make_payment(customer, total)
main()