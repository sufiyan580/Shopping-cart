# # cart={item_name:{item_name,quantity,price}}
# # 1.display 2.add  3.edit  4.delete 5.exit

cart={}
while True:
    u=int(input(" 1.display \n 2.add \n 3.edit \n 4.delete \n 5.exit \n enter the choice :"))
    if u==1:
        print(""" 1. To view whole cart\n 2. To view a product""")
        ch=int(input("enter your choice:"))
        if ch==1:  
            if cart=={}:
                print("cart is empty")
            else:
                print(cart)  
        elif ch==2:
            av=input("enter the name of the product to view :")
            if av in cart:
                 print(cart[av])
            else:
                print("No such product found")
    elif u==2:
        n=input("enter the name of item :")
        q=int(input("enter the quantity :"))    
        p=int(input("enter the price :"))
        cart[n]={"name":n,"quantity":q,"price":p}
    elif u==3:    
        e=input("enter the name of the item to edit :")
        if e in cart:
            u1=input("enter the field to edit :")
            if u1=="name":
                new_item=input("enter the name of new item :")
                x=cart.pop(e)
                cart[new_item]=x
                cart[new_item]["name"]=new_item
                print("Name is updated")
            elif u1=="quantity":
                new_q=int(input("enter the quantity :"))    
                cart[e]["quantity"]=new_q
                print("Quantity is updated")
            elif u1=="price":
                new_price=int(input("enter the new price :"))
                cart[e]["price"]=new_price
                print("Price is updated")
            else:
                print("invalid field")        
        else:
            print(e,"not in cart") 
    elif u==4:
        d1=input("enter name of item to remove :")
        if d1 in cart:
            cart.pop(d1)
            print("the item is removed")
        else:
            print(d1,"is not in the cart")                   
    elif u==5:
        print("EXITING...")
        break 
    else:
        print("invalid choice")       