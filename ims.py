import os

class Inventory:
    def __init__(self):
        self.price_file = 'price.txt'
        self.sold_file = 'sold.txt'
        self.stock_file = 'stock.txt'
        self.revenue_file = 'revenue.txt'
        self.user_file = 'user.txt'
        self.password_file = 'password.txt'
        self.user_level_file = 'user_level.txt'
        self.item_name_file = 'item_name.txt' # Added
        self._initialize_files()
        self.cur_user = None

        # Ensure all files exist


    def _initialize_files(self):
        for file in [self.price_file, self.sold_file, self.stock_file, self.revenue_file, self.user_file, self.password_file, self.user_level_file, self.item_name_file]:
            if not os.path.exists(file):
                with open(file, 'w') as f:
                    f.write('\n')  # Create an empty file if it does not exist

    def add_item(self, price, sold, stock):
        with open(self.price_file, 'a') as f:
            f.write(f"{price}\n")
        with open(self.sold_file, 'a') as f:
            f.write(f"{sold}\n")
        with open(self.stock_file, 'a') as f:
            f.write(f"{stock}\n")
        self.update_revenue()

    def remove_item(self, index):
        item = self._read_file(self.item_name_file)
        try:
            print('The item is', item[index - 1])
            ask = input('Are you sure? (y, n):', )
            if ask == 'y':
                print('Item removed')
                pass
            elif ask == 'n':
                return
            self._remove_line(self.price_file, index - 1) # Did not have index - 1
            self._remove_line(self.sold_file, index - 1)
            self._remove_line(self.stock_file, index - 1)
            self._remove_line(self.item_name_file, index - 1)
            self.update_revenue()
        except IndexError:
            print("No such item exists")

    def update_item(self, index, price=None, sold=None, stock=None):
        if price is not None:
            self._update_line(self.price_file, index, price)
        if sold is not None:
            self._update_line(self.sold_file, index, sold)
        if stock is not None:
            self._update_line(self.stock_file, index, stock)
        self.update_revenue()

    def view_inventory(self):
        prices = self._read_file(self.price_file)
        sold = self._read_file(self.sold_file)
        stock = self._read_file(self.stock_file)
        revenue = self._read_file(self.revenue_file)
        name = self._read_file(self.item_name_file)
        # Added item name
        for i in range(len(prices)):
            print(f"Item {i + 1}: name: {name[i]}, Price: {prices[i]}, Sold: {sold[i]}, Stock: {stock[i]}, Revenue: {revenue[i]}")

    def search_item(self, index):
        prices = self._read_file(self.price_file)
        sold = self._read_file(self.sold_file)
        stock = self._read_file(self.stock_file)
        revenue = self._read_file(self.revenue_file)

        if index < len(prices):
            print(
                f"Item {index + 1}: Price: {prices[index]}, Sold: {sold[index]}, Stock: {stock[index]}, Revenue: {revenue[index]}")
        else:
            print("Item not found.")

    def update_revenue(self):
        prices = self._read_file(self.price_file)
        sold = self._read_file(self.sold_file)
        revenues = [float(prices[i]) * int(sold[i]) for i in range(len(prices))]

        with open(self.revenue_file, 'w') as f:
            for revenue in revenues:
                f.write(f"{revenue}\n")

    def _remove_line(self, file, index):
        lines = self._read_file(file)
        if 0 <= index < len(lines):
            del lines[index]
            with open(file, 'w') as f:
                f.writelines('\n'.join(lines) + '\n')

    def _update_line(self, file, index, new_value):
        lines = self._read_file(file)
        if 0 <= index < len(lines):
            lines[index] = str(new_value) + '\n'
            with open(file, 'w') as f:
                f.writelines(lines)

    def _read_file(self, file):
        with open(file, 'r') as f:
            return [line.strip() for line in f.readlines() if line.strip()]

    def low_stock_alert(self):
        sold = self._read_file(self.sold_file)
        stock = self._read_file(self.stock_file)
        for i in range(len(sold)):  # Iterate over actual number of items
            if int(sold[i]) * 2 > int(stock[i]):
                print(f'Low stock alert for item {i + 1}')


    def log_in(self):
        user = self._read_file(self.user_file)
        password_list = self._read_file(self.password_file)
        level_list = self._read_file(self.user_level_file)
        while True:
            username = input("Username: ")
            password = input("Password: ")
            for i in range(len(user)):
                if user[i] == username.strip() and password_list[i] == password.strip():
                    current_user = user[i]
                    print("Logged in successfully.")
                    level = level_list[i]
                    return level
            else:
                print("Incorrect username or password.")

    def edit_user(self):
        users = self._read_file(self.user_file)
        password_list = self._read_file(self.password_file)
        level_list = self._read_file(self.user_level_file)
        if int(level) == 1:
            action = input('add user (1), edit user (2), remove user (3): ')
            match action:
                case '1':
                    username = input('user name: ')
                    password = input('password: ')
                    userlevel = input('user level: ')
                    with open(self.user_file, 'a') as f:
                        f.write(f"{username}\n")
                    with open(self.password_file, 'a') as f:
                        f.write(f"{password}\n")
                    with open(self.user_level_file, 'a') as f:
                        f.write(f"{userlevel}\n")
                case '2':
                    i = 0
                    for user in users:
                        print(f"User {i + 1}: {user}")
                        i += 1
                    index = int(input("Index: "))
                    new_value = input('new value: ')
                    self._update_line(self.user_file, index, new_value)


inventory = Inventory()
#inventory.add_item(100, 5, 10)
#inventory.add_item(150, 3, 20)
level = inventory.log_in()


while True:
    use = input('What function do you want to use? add item(1) remove item(2) view inventory(3) search item(4) update item(5) edit user(6) exit(7): ', )
    match use:
        case '1':
            if int(level) == 1:
                inventory.add_item(input('Price: '), input('Sold: '), input('Stock: '))
                print('Item added')
            else:
                print('You do not have permission to do that.')
        case '2':
            if int(level) == 1:
                inventory.view_inventory()
                inventory.remove_item(int(input('Index:', )))
                #not knowing the item
            else:
                print('You do not have permission to do that.')
        case '3':
            if 1 <= int(level) <= 3:
                inventory.view_inventory()
            else:
                print('You do not have permission to do that.')
        case '4':
            if 1 <= int(level) <= 4:
                inventory.search_item(int(input('index:', )))
            else:
                print('You do not have permission to do that.')
        case '5':
            if int(level) == 1:
                inventory.update_item((int(input('index: ')) - 1), input('price: '), input('sold: '), input('stock: '))
                print('item updated')
            else:
                print('You do not have permission to do that.')
        case '6':
            inventory.edit_user()
        case '7':
            break
    inventory.low_stock_alert()


# Example usage
#if __name__ == "__main__":
    # = Inventory()

    # Example operations
    #inventory.add_item(100, 5, 10)
    #inventory.add_item(150, 3, 20)
    #inventory.view_inventory()
    #inventory.update_item(0,10, 20, 15)
    #inventory.view_inventory()
    #inventory.search_item(1)
    #inventory.remove_item(0)
    #inventory.view_inventory()