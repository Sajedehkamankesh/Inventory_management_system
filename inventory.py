while True:
    print("\n===== Inventory Management System =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Delete Product")
    print("5. Edit Product")
    print("6. Exit")

    choice = input("Select an option: ")

    if choice == "1":
        name = input("Product Name: ")
        quantity = input("Quantity: ")
        price = input("Price: ")

        with open("inventory.txt", "a") as file:
            file.write(f"{name},{quantity},{price}\n")

        print("Product added successfully!")

    elif choice == "2":
        try:
            with open("inventory.txt", "r") as file:
                products = file.readlines()

            if len(products) == 0:
                print("Inventory is empty.")
            else:
                print("\n===== Product List =====")
                for product in products:
                    name, quantity, price = product.strip().split(",")
                    print(f"Name: {name}")
                    print(f"Quantity: {quantity}")
                    print(f"Price: {price}")
                    print("-------------------------")

        except FileNotFoundError:
            print("Inventory file not found.")

    elif choice == "3":
        search = input("Enter product name: ")
        found = False

        try:
            with open("inventory.txt", "r") as file:
                for product in file:
                    name, quantity, price = product.strip().split(",")

                    if name.lower() == search.lower():
                        print("\nProduct Found!")
                        print(f"Name: {name}")
                        print(f"Quantity: {quantity}")
                        print(f"Price: {price}")
                        found = True
                        break

            if not found:
                print("Product not found.")

        except FileNotFoundError:
            print("Inventory file not found.")

    elif choice == "4":
        delete_name = input("Enter product name to delete: ")
        found = False
        new_products = []

        try:
            with open("inventory.txt", "r") as file:
                for product in file:
                    name, quantity, price = product.strip().split(",")

                    if name.lower() == delete_name.lower():
                        found = True
                    else:
                        new_products.append(product)

            with open("inventory.txt", "w") as file:
                file.writelines(new_products)

            if found:
                print("Product deleted successfully!")
            else:
                print("Product not found.")

        except FileNotFoundError:
            print("Inventory file not found.")

    elif choice == "5":
        edit_name = input("Enter product name to edit: ")
        found = False
        new_products = []

        try:
            with open("inventory.txt", "r") as file:
                for product in file:
                    name, quantity, price = product.strip().split(",")

                    if name.lower() == edit_name.lower():
                        found = True

                        new_name = input("New Name: ")
                        new_quantity = input("New Quantity: ")
                        new_price = input("New Price: ")

                        new_products.append(f"{new_name},{new_quantity},{new_price}\n")
                    else:
                        new_products.append(product)

            with open("inventory.txt", "w") as file:
                file.writelines(new_products)

            if found:
                print("Product updated successfully!")
            else:
                print("Product not found.")

        except FileNotFoundError:
            print("Inventory file not found.")

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid option!")