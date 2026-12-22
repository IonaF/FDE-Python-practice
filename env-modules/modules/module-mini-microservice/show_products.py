def show_products(product_list):
    print("\nAvailable products:")
    for name, price in product_list.items():
        print(f"{name}: Rs. {price}")

    return product_list