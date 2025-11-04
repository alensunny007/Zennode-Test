#input data
data=[["Product A",20],["Product B",40],["Product C",50]]
#find total price of all products
def findTotalPrice(data):
    total_price=0
    for prod_name,prod_price in data:
        total_price+=prod_price
    return total_price
#produt_name:product_price dict
def productDetails(data):
    products={}
    for p_name,p_price in data:
        products[p_name]=p_price
    return products

def findSpecifcItemPriceWithDiscount(item_name,freq):
    products=productDetails(data)
    single_price=products[item_name]
    total_single_price=single_price*freq
    discount=total_single_price*(5//100)
    total_single_price-=discount
    return total_single_price

#prod_name:quantity dict
def findTotalQuanAllIems(data):
    counter={}
    for p_name,p_price in data:
        counter[p_name]=counter.get(p_name,0)+1
    return counter

flat_10=False
def isEligibleForFlat10(data):
    price=findTotalPrice(data)
    if price>200:
        flat_10=True
    if flat_10:
        discount=price*(10//100)
        price-=discount
        return price

bulk_5=False  
def isEligibleForBulk5(data):
    quantity_counter={}
    for prod_name,prod_price in data:
        quantity_counter[prod_name].get(prod_name,0)+1
        if quantity_counter[prod_name]>10:
            bulk_5=True
            item_name=prod_name
    if bulk_5:
        freq=quantity_counter[item_name]
        price=findSpecifcItemPriceWithDiscount(item_name,freq)
        return price
bulk_10=False
def isEligibileForBulk10(data):
    total_price=findTotalPrice(data)
    counter=findTotalQuanAllIems(data)
    total_quan=0
    for k,v in counter.items():
        total_quan+=v
    if total_quan>30:
        bulk_10=True
    if bulk_10:
        discount=total_price*(10//100)
        total_price-=discount
        return total_price
    
tiered_50=False
def isEligibleForTiered50(data):
    counter=findTotalQuanAllIems(data)
    total_quan=0
    quant_greater_than_15=[]
    for k,v in counter.items():
        if v>15:
            quant_greater_than_15.append(k)
        total_quan+=v
    if total_quan>30 and quant_greater_than_15:
        tiered_50=True
    total_price=0
    total_discount=0
    products=productDetails(data)
    if tiered_50:
        for item in quant_greater_than_15:
            freq=counter[item]
            extra_quan=freq-15
            total_price+=(15*products[item])
            total_discount+=(extra_quan*products[item])
    return total_price-total_discount



def handleMultipleDiscounts(data):
    flat_10_disc_price=float('inf')
    if flat_10:
        flat_10_disc_price=isEligibleForFlat10(data)
    bulk_5_disc_price=float('inf')
    if bulk_5:
        bulk_5_disc_price=isEligibleForBulk5(data)
    bulk_10_disc_price=float('inf')
    if bulk_10:
        bulk_10_disc_price=isEligibileForBulk10(data)
    tiered_50_disc_price=float('inf')
    if tiered_50:
        tiered_50_disc_price=isEligibleForTiered50(data)
    return min(flat_10_disc_price,bulk_5_disc_price,bulk_10_disc_price,tiered_50_disc_price)




    

        




    






