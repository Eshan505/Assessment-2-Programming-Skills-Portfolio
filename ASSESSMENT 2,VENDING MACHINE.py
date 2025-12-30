
"""
assessment 2 
intro to programming
vending machine 
"""
import pyttsx3

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)#this provides text to speech capabilities voices[1] is male voice

def speak(audio):#function speak defined
    engine.say(audio)
    engine.runAndWait()#runs so that the it can speak the audio.


items={
    "Drinks": {
        "A1": {"name":"Coffee","price":3.0,"stock":10},
        "A2": {"name":"Tea","price":1.5,"stock":7},
        "A3": {"name":"soda","price":2.5,"stock":15},
        "A4": {"name":"water","price":1.0,"stock":20},
        },
    "Chips": {
        "B1": {"name":"LAYS","price":4.0,"stock":10},
        "B2": {"name":"CHEETOS","price":5.0,"stock":13},
        "B3": {"name":"PRINGLES","price":6.0,"stock":8},
        },
    "Chocolate": {
        "C1": {"name":"KITKAT","price":3.0,"stock":8},
        "C2": {"name":"SNICKERS","price":2.0,"stock":9},
        "C3": {"name":"GALAXY","price":4.0,"stock":7},
        }
}#dictionary that contains the list of items and its price and stocks available
print("____MENU___")#prints menu

print("\n")#Leaves a line in between

print("--- DRINKS ---")
for code, item in items["Drinks"].items():#This accesses the Drinks section of the dictionary and shows the values in Drinks section only  
    print(code," - ", item['name']," | Price: $",item['price']," | Stock: ",item['stock'])#this prints the code of the item in the drinks section the name of the item the price and the stock

print("\n--- CHIPS ---")
for code, item in items["Chips"].items():#This accesses the Chips section of the dictionary and shows the values in Chips section only 
    print(code," - ",item['name']," | Price: $",item['price']," | Stock: ",item['stock'])#this prints the code of the item in the chips section the name of the item the price and the stock

print("\n--- CHOCOLATES ---")
for code, item in items["Chocolate"].items():#This accesses the Chocolate section of the dictionary and shows the values in chocolate section only 
    print(code," - ",item['name']," | Price: $",item['price']," | Stock: ",item['stock'])#this prints the code of the item in the chocolates section the name of the item the price and the stock

print("\n")#Leaves a line in between

def item_select(code):#function is defined to check whether the code is in the specific section
    for section in items:#for loop used to check the main keys in the dictionary like Drinks,CHIPS,CHOCOLATES
        if code in items[section]:#if the code is in the section like A1 in drinks then 
            return items[section][code]#it returns the name price and stock if the code is found in the section
    return None#this runs only when the loop is finished and they do not find a code.

#main vending machine code
def main():#defines the main function
    try:#we use try so that the code can try this code
        input_money=float(input("Insert Cash (e.g: 10.0): $"))#user input required to ask how much money to insert to vending machine
    except ValueError:#we use except so that this code can run instead of the program crashing and resulting in an error
        print("Invalid Input,Please enter a valid amount.")#this code runs in the case of any error
        return#this stops the function right away if print("Invalid Input,Please enter a valid amount.") is displayed so it never starts running the main function
    
    itemsPurchased=[]#Variable itemsPurchased created to store the purchased items
    total_spent=0.0#variable named total_spent created and sets it original amount to 0.0
    
    while True:#do while loop created so that it keeps running the loop until you break it by typing no
        inputedCode=input("Enter the code for the item you want (or type 'none' to exit):").upper()#creates variable inputedCode to ask for the code to be inputed .upper() used to convert answer to uppercase
        
        if inputedCode=="NONE":#if criteria used if inputedCode==NONE break the loop and ends the vending machine
            break#this break the loop 
        
        selected_item = item_select(inputedCode)# variable selected_item created so that it calls the function using this varibale instead of constantly having to call it everytime

        if selected_item is None:# checks if item select function returned none basically finding no code 
            print("Invalid code,Try Again")#prints this statement if invalid code 
            
        elif selected_item["stock"]<=0:# if code exists and the stock is less than or equal to 0 
            print(item_select(inputedCode)['name'],"is out of stock,please select another item.")#prints that the selected item is out of stock
        
        elif input_money<selected_item["price"]:#if code exist and stock available but the inputed money is less than the price of item 
            print("Insufficient funds to buy this item")#prints error message saying insufficient funds
        
        else:#This runs only if the inputed code is correct stock is available and inputed money is more than the price of the selected item
            input_money-=selected_item["price"]#subtracts the items price from user inputed money using assignment operators
            total_spent += selected_item["price"]# adds the items price to the total_spent variable using assignment operator
            selected_item["stock"]-=1#decreases items stock by 1 using assignment operator
            itemsPurchased.append(selected_item['name'])#this adds the name of the selected item to the itemsPurchased list
            
            print("Dispensing ",selected_item['name'])# prints message saying the selected item is dispensed
            print("Remaining Balance: $",input_money)#prints users remaining balance after the purchase
            
            #if user wants to keep buying more items
            user_choice=input("Would you like to buy another item? (yes/no): ").lower()#asks the user if they want to buy more items .lower() used to convert into lowercase characters
            if user_choice != "yes":#if condition used if user_choice is not equal to yes 
                break#then it breaks the loop 
    
    # End of transaction
        print("\n")
        
    if itemsPurchased:#this prints the bill of the vending machine if itemsPurchased isnt empty
        print("\nTransaction Completed.")#prints message saying transaction completed
        print("Items bought:", ", ".join(itemsPurchased))#prints a message showing the user a list of items they bought
        speak("Transaction completed. You bought " + ", ".join(itemsPurchased))#says a message saying what all items the user bought
    print(f"Total spent: ${total_spent:.2f}")#shows the total amount of money the user spent to 2 decimal places 
    print(f"Change returned: ${input_money:.2f}")#shows the amount of change received to 2 decimal places         
    
main()#runs the main function
    


            
    


