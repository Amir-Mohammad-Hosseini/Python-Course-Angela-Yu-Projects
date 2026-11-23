from menu import Menu , MenuItem
from  money_machine import MoneyMachine
from coffee_maker import CoffeeMaker

menu = Menu()
money_machine = MoneyMachine()
coffee_maker = CoffeeMaker()

is_on = True


coffee_maker.report()
money_machine.report()

while is_on:
    options = menu.get_items()
    user_order = input(f"What would you like? ({options}):").strip().lower()
    if user_order == "off":
        is_on = False
    elif user_order == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(user_order)
        is_resource_enough = coffee_maker.is_resource_sufficient(drink)
        is_money_enough = money_machine.make_payment(drink.cost)
        if is_resource_enough and is_money_enough:
            coffee_maker.make_coffee(drink)