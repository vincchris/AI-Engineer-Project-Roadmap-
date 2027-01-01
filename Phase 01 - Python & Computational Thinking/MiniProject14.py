# Mini Project 14 — Shopping Cart CLI
print("====== Shopping Cart CLI ========")
product = []

while True:
  print("""
    1. Add Products
    2. Show Products
    3. Count Sub Total Products and Purchase
    4. Delete Products
    5. Calculate Discount on Total Purchase Amount
    6. Exit
""")
  user_input = input("Your Choose : ")

  if user_input == "1":
    print("======= Add Products ========")
    input_product = input("Input Product : ")
    price_product = int(input("Input Price : "))

    if price_product == 0:
      print("Please Input Price")
      product.append(None)
    else:
      product.append(price_product)

    if input_product == "":
      print("Please Fill the Input!")
      product.append(None)
    else:
      product.append(input_product)

  elif user_input == "2":
    print("======== Show Products =======")
    print(product.append())

  elif user_input == "3":

  elif user_input == "6":
    print("Goodbye!")
    break

  else:
    print("Plese input a valid options")