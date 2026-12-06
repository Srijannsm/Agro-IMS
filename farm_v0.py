movements = [
        {"name": "Onions", "change": +100, "reason": "harvest", "date": "2083.08.22"},
        {"name": "Onions", "change": -10, "reason": "sell", "date": "2083.09.22"},
        {"name": "Marigold", "change": -10, "reason": "sell", "date": "2083.09.22"},
        {"name": "Onions", "change": +100, "reason": "harvest", "date": "2083.10.22"},
        {"name": "Onions", "change": -50, "reason": "sell", "date": "2083.11.22"},
    ]

def get_stock(movements, name):
        qty = 0
        for item in movements:
            if (item['name'] == name):
                qty += item['change']
                
        return qty   

print(f"Onions: {get_stock(movements, 'Onions')} kg")

def add_stock(movements, name, amount, reason, date):
        if amount <= 0:
            return ("Can't add this amount to the stock : Amount must be greater than 0")
        else:
            movements.append(
                {"name": name, "change": amount, "reason": reason, "date": date},
            )
        return (f"{name} is increased by {amount} kgs in stock")

print(add_stock(movements, 'Marigold', 20, 'harvest', '2083.11.25'))
print(add_stock(movements, 'Onions', -5, 'harvest', '2083.11.25'))
print(movements)

def remove_stock(movements, name, amount, reason, date):
        if amount <= 0:
                return ("Can't remove this amount from the stock : Amount must be greater than 0")
        current = get_stock(movements, name)
        if (current < amount ):
            return (f"Not enough {name}: have {current} kg, asked for {amount} kg.")
        else:
            movements.append(
                {"name": name, "change": -amount, "reason": reason, "date": date},
            )
        return (f"{name} is reduced by {amount} kgs from the stock")

print(remove_stock(movements, 'Onions', -50, 'Sell', '2083.11.25'))
print(movements)
print(f"Onions: {get_stock(movements, 'Onions')} kg")

def get_history(movements, name):
        history = []
        for item in movements:
            if item['name'] == name:
                history.append({
                    'date': item['date'],
                    'change': item['change'], 
                    'reason': item['reason']   
                })
        return history

print(f" History of Onions : {get_history(movements, 'Onions')}")