# Add built in calculator
# ha may remove nas part maupay unta kon nakikita an mga items para maaram hira kon ano an ig reremove
# Something to fix, when you add and just enter it without puting an iput it errors


import json
import os
import sys
import time
import inflect

folder_name = "Product_Storage_System_Project"
filename = "Storage_System.json"

full_path = os.path.join(folder_name, filename)

if not os.path.exists(folder_name):
    print(f"Warning: The folder '{folder_name}' does not exist.")

# Load data if it exists, otherwise use your default
if os.path.exists(full_path):    
    with open(full_path, "r") as f:
        storage_system = json.load(f)
else:
    print('No item/s in storage')
    storage_system = {}

#-----------------------------------------------------------------------------------------------------

def clear_screen():
    # 'nt' means Windows, 'posix' includes Mac and Linux
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

#-----------------------------------------------------------------------------------------------------

def quit_or_continue():
    
    while True:
        
        print('Press q to quit')
        print('Press c to continue')
        decision = input('Decision: ').lower()

        if decision == 'q':
            clear_screen()
            exit_loop = False
            return sys.exit()
         
        elif decision == 'c':
            clear_screen()
            exit_loop = True
            break
         
        else:
            print("\033[3A\033[J", end="")
            continue

#-----------------------------------------------------------------------------------------------------

def product_view():
    
    if storage_system:
        for details in storage_system.values():
            print(f"\n\tProduct: {details['pro']}\n\tPrice: {details['price']}₱")
    else:
        print('\n\tNo item/s in storage\n')
        
#------------------------------------------------------------------------------------------------------    
    
def check_for_symbols(user_string):
    for char in user_string:
        # .isalnum() returns True if the character is a Letter or a Number
        if not char.isalnum() and not char.isspace():
            return True
    
#------------------------------------------------------------------------------------------------------
    
def save_and_arrange_to_storage():
    
    
    
    # Saves the input
    with open(full_path, "w") as f:
        json.dump(storage_system, f, indent=4)

#------------------------------------------------------------------------------------------------------

def save_to_storage():
    # Saves the input
    with open(full_path, "w") as f:
        json.dump(storage_system, f, indent=4)

#------------------------------------------------------------------------------------------------------

def try_or_others():
    
    while True:
        print('Press t to try again')
        print('Press o for other choices')
        
        choice = input('Input choice: ')
        
        if choice == 't':
            clear_screen()
            break
        
        if choice == 'o':
            clear_screen()
            quit_or_continue()
            return True
        
        else:
            clear_screen()
            print('Wrong Input\n')
            continue

#------------------------------------------------------------------------------------------------------

while True:
    
    exit_loop = True
        
    print('Press v to view all products')
    print('Press a to add a product')
    print('Press r to remove a product')
    print('Press p to put a price to a selected product')
    print('Press s for search')
    print('Press c to clear all products in the storage')
    print('Press q to quit')
    
    option_input = input('\n\tInput your choice: ').lower()
    
    if option_input in ['v', 'a', 'r', 'p', 's', 'c', 'q']:
     
#-----------------------------------------------------------------------------------------------------                   
                   
        match option_input:
                       
            case 'v': 
                
                    
                    clear_screen() # This Removes the Option Page
                    
                    if storage_system: # Boolean (True or False)
                        
                        print("-----------------------------------")
        
                        product_view()
                            
                        print("\n-----------------------------------\n")
                        
                        quit_or_continue()   
                            
                    if not storage_system: # Boolean (True or False)
                        
                        clear_screen()
                        
                        print('\n\t--------------------')
                        print('\n\tNo item/s in storage\n')
                        print('\t--------------------\n')
                        
                        quit_or_continue()     
                        
#------------------------------------------------------------------------------------------------------------
            case 'a':  
#------------------------------------------------------------------------------------------------------------                
                    
                    clear_screen() # This Removes the Option Page
                    
                    while True:     
                        
                        p = inflect.engine()

                        product = input("Input a product: ").strip().capitalize()

                        # convert plural to singular
                        product = p.singular_noun(product) or product
                        
                        # This Check's if the product is a digit / number    
                        if not product or product.isdigit():
                            print('Wrong input: Name cannot be a number or empty.')
                            time.sleep(3)
                            print("\033[1A\033[2K\033[1A\033[2K", end="")
                            continue # Goes back to the 'input' line
                            
                        is_duplicate = any(
                            str(item.get("pro", "")).capitalize() == product 
                            for item in storage_system.values()
                            )
                        # This check's if the product is duplicate
                        if is_duplicate:
                            print(f'Error: {product} is already in the dictionary!')
                            time.sleep(3)
                            print("\033[1A\033[2K\033[1A\033[2K", end="")
                            continue # Goes back to the 'input' line
                        
                        
                        # This checks if the product has a symbol
                        if check_for_symbols (product): 
                            print(f'Error: {product} has a symbole, remove the symbol!')
                            time.sleep(3)
                            print("\033[1A\033[2K\033[1A\033[2K", end="")
                            continue # Goes back to the 'input' line
                            
                        else:
                            break 
                    
                    while True:
                        
                        input_price = input('Input price: ')

                        # This checks if the input_price has a symbol
                        if check_for_symbols (input_price): 
                            print(f'Error: {input_price} has a symbol, remove the symbol!')
                            time.sleep(3)
                            print("\033[1A\033[2K\033[1A\033[2K", end="")
                            continue # Goes back to the 'input' line

                        # This check's if the input_price is a digit
                        if input_price.isdigit():
                            price = float(input_price)
                            break # Breaks the loop
                        
                        # This is a default return if the input_price is still a string
                        else:
                            print(f'Error: {input_price} has a letter, remove letter')
                            time.sleep(3)
                            print("\033[1A\033[2K\033[1A\033[2K", end="")
                            continue # Goes back to the 'input' line

                    existing_nums = []
                    for k in storage_system.keys():
                        try:
                            # splits 'item_5' into ['item', '5'] and takes the '5'
                            num = int(k.split('_')[1])
                            existing_nums.append(num)
                        except (IndexError, ValueError):
                            continue

                    # 2. Find the highest number or start at 0 if empty
                    next_num = max(existing_nums, default=0) + 1
                    new_key = f'item_{next_num}'

                    storage_system.update({new_key:{'pro': product, 'price': price}})
                    
                    save_to_storage()
                    
                    # product view
                    print("-----------------------------------")
        
                    product_view()
                        
                    print("\n-----------------------------------\n")
                    
                    quit_or_continue()
                    
#--------------------------------------------------------------------------------------------------------------                                
            case 'r':
#--------------------------------------------------------------------------------------------------------------                
                    
                    clear_screen() # This Removes the Option Page
                    
                    if not storage_system:
                        
                        print('\n\t--------------------')
                        product_view()
                        print('\t--------------------\n')
                        
                    else:  
                        
                        while True:
                            
                            input_del = input("Product to remove: ").strip().lower()
                            found_key = None
                            
                            # Finds the product in the storage system
                            for key, details in storage_system.items():
                                if details['pro'].lower() == input_del:
                                    found_key = key
                                    break
                            
                            if found_key:
                                
                                # Removes the product through found_key
                                storage_system.pop(found_key)
                                print('\n\nSuccessfully removed!\n\n')
                                
                                save_to_storage()
                                
                                # Show updated list
                                print("\n-----------------------------------")
                                product_view()
                                print("\n----------Changes saved!----------\n")
                                
                                quit_or_continue()
                                break
                                
                            else:
                                print("\nNo product found.\n")
                                
                                if try_or_others():
                                    break
                                 
#---------------------------------------------------------------------------------------------------------------     
            case 'p':
#---------------------------------------------------------------------------------------------------------------                
                    
                    clear_screen() # This Removes the Option Page
                    
                    while True:
                    
                        input_product = input("Product to change price: ")
                        
                        # This Check's if the product is a digit / number    
                        if not input_product or input_product.isdigit():
                            print('Wrong input: Name cannot be a number or empty.')
                            time.sleep(3)
                            print("\033[1A\033[2K\033[1A\033[2K", end="")
                            continue # Goes back to the 'input' line
                            
                        is_duplicate = any(
                            str(item.get("pro", "")).capitalize() == input_product 
                            for item in storage_system.values()
                            )
                        # This check's if the product is duplicate
                        if is_duplicate:
                            print(f'Error: {input_product} is already in the dictionary!')
                            time.sleep(3)
                            print("\033[1A\033[2K\033[1A\033[2K", end="")
                            continue # Goes back to the 'input' line
                        
                        
                        # This checks if the product has a symbol
                        if check_for_symbols (input_product): 
                            print(f'Error: {input_product} has a symbole, remove the symbol!')
                            time.sleep(3)
                            print("\033[1A\033[2K\033[1A\033[2K", end="")
                            continue # Goes back to the 'input' line
                            
                        if input_product:
                            found_data = None
                            found_key = None
                            
                            # Finds the product in the storage_system
                            for key, details in storage_system.items():
                                if details['pro'].lower() == input_product:
                                    found_key = key
                                    found_data = details
                                    break
                            break    
                        
                    while True:
                            if found_key:
                        
                                new_price = int(input("New price: "))
                                
                                    # This checks if the input_price has a symbol
                                if check_for_symbols (new_price): 
                                    print(f'Error: {new_price} has a symbol, remove the symbol!')
                                    time.sleep(3)
                                    print("\033[1A\033[2K\033[1A\033[2K", end="")
                                    continue # Goes back to the 'input' line

                                # This check's if the input_price is a digit
                                if new_price.isdigit():
                                    price = float(new_price)
                                    break # Breaks the loop
                                
                                # This is a default return if the input_price is still a string
                                else:
                                    print(f'Error: {new_price} has a letter, remove letter')
                                    time.sleep(3)
                                    print("\033[1A\033[2K\033[1A\033[2K", end="")
                                    continue # Goes back to the 'input' line
                            
                            else:
                                
                                print("\nNo product found.\n")
                                        
                                if try_or_others():
                                    break    
                    
                    storage_system.update({key:{'pro': details['pro'], 'price': new_price}})
                    
                    save_to_storage()
                        
                    print("\n-----------------------------------")
                    product_view()
                    print("\n----------Changes saved!----------\n")
                    
                    quit_or_continue()
                    break
                            
                        
                        
#---------------------------------------------------------------------------------------------------------------
            case 's':
#---------------------------------------------------------------------------------------------------------------                
                    
                    while True:
                        
                            clear_screen() # This Removes the Option Page
                            
                            search = input('Input a product: ').lower()
                            
                            found_data = None
                            found_key = None
                            
                            for key, details in storage_system.items():
                                if details['pro'].lower() == search:
                                    found_key = key
                                    found_data = details
                                    break
                            
                            if storage_system: 
                                
                                print("\n----------------------------------")
                                
                                print(f'\n\tProduct: {search}')
                                print(f'\tPrice: {found_data['price']}₱\n')
                                
                                print("\n----------------------------------\n")
                                
                                quit_or_continue()
                                break
                                    
                            else:
                                
                                print("\nNo product found.\n")
                                            
                                if try_or_others():
                                    break
                               
                      
#---------------------------------------------------------------------------------------------------------------
# Looping problem in here to fix                        
            case 'c':
#---------------------------------------------------------------------------------------------------------------                
                    
                    while True:
                        
                        clear_screen() # This Removes the Option Page
                        
                        print('Are you sure you want to clear all your data?\n')
                        print('Press c to clear')
                        print('Press n for no')
                        
                        choice = input('Input choice: ').lower()
                        print('')
                        
                        if choice == 'c':
                            storage_system.clear()
                            
                            save_to_storage()
                            
                            clear_screen()
                                
                            print('Storage has been cleared!\n')
                            
                            quit_or_continue()
                            break    
                                
                        elif choice == 'n':
                            clear_screen()
                            break # Just skip to the next prompt
                        
                        else:
                            clear_screen
                            
                            print('Wrong input!')
                            time.sleep(1)
                            
                            clear_screen()
                            pass # Invalid input, restart the "Are you sure?"

#---------------------------------------------------------------------------------------------------------------                
            case 'q':
#---------------------------------------------------------------------------------------------------------------                            
                    clear_screen() # This Removes the Option Page
                    
                    print('Are you sure you want to quit?\n')
                    
                    print('Press y for yes')
                    print('Press n for no')
                    
                    decision = input('Decision: ').lower()
                    
                    if decision == 'y':
                        clear_screen()
                        break  
                    else:
                        clear_screen()
                        continue 
                    
#---------------------------------------------------------------------------------------------------------------
    
    else:
        
        clear_screen()
        
        print('Wrong input, try again!\n')
        
        time.sleep(1)
        print("\033[1A\033[2K\033[1A\033[2K", end="")
        
        clear_screen
        
        continue # Goes back to the 'input' line
            
        
        
        
        
        
        
        
             