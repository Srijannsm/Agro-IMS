inventory = [
    {"name": "Onions", "quantity": 100, "units": "kg"},
    {"name": "Marigold", "quantity": 50, "units": "kg"},
    {"name": "Papaya", "quantity": 30, "units": "kg"},
]

def show_stock(inventory):
    for item in inventory: 
       print(f"{item['name']} : {item['quantity']} {item['units']}")

def add_stock(inventory, name, amount):
    for item in inventory:
        if name == item['name']:
            item['quantity'] += amount    
            return (f"{item['name']} is increased by {amount} {item['unit']}")
        
    return "NO SUCH ITEM IS LISTED ON YOUR INVENTORY"
        

def remove_stock(inventory, name, amount):
    for item in inventory:
            if (name == item['name']):
                if (amount <= item['quantity']):
                    item['quantity'] -= amount    
                    return (f"{item['name']} is decreased by {amount} {item['unit']}")
            
                else:
                    return (f"Not enough {item['name']} : have {item['quantity']} {item['units']}, asked for {amount} {item['units']}")
            
    return "NO SUCH ITEM IS LISTED ON YOUR INVENTORY"


# name = input ("Enter the name of Item")                
# amount = int(input ("Enter the amount of quantity"))


print(add_stock(inventory, "Marigold", 10))
print(remove_stock(inventory, "Marigold", 25))
print(remove_stock(inventory, "Marigold", 1000))
print(remove_stock(inventory, "Banana", 1000))
show_stock(inventory)        