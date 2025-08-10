produce = {
    'jackfruit': {
        'price': 1000,
        'stock': 10,
    },
    'Onions': {
        'price': 100,
        'stock': 200,
    },
    'Tomatoes': {
        'price': 300,
        'stock': 100,
    },
}

#creating a shopping list
shopping_list = ['jackfruit', 'Onions', 'Tomatoes', 'Avocadoes', 'potatoes']

def calculate_bill(produce_items, customer_list):
    total_cost = 0
    for item in customer_list:
        if item in produce_items.keys():
            print(f"Adding {item} to the cart")

            #accessing the produce
            item_details = produce_items[item]

            #accessing price of the produce
            item_price = item_details['price']

            #adding the price of the particular produce to the total cost
            total_cost += item_price
        else:
            print(f"Sorry we are out of stock for {item}")
    return total_cost
final_bill = calculate_bill(produce, shopping_list)
print(f"Your final bill is UGX {final_bill}")