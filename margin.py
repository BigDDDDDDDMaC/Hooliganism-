revenue = float(input("Revenue: $")) 
carrier_cost = float(input("Carrier Cost: $")) 
customer = input ("Customer: ")
miles = float(input("Miles: "))

load_number = input("Load #: ")
origin = input("Origin: ")
destination = input("Destination: ")

margin = revenue - carrier_cost 
margin_percent = (margin / revenue) *100

target_margin = revenue * 0.20
above_target = margin - target_margin 

revenue_per_mile = revenue / miles 
carrier_per_mile = carrier_cost / miles
margin_per_mile = margin / miles 

target_margin = revenue * 0.20
above_target = margin - target_margin

 
if margin_percent >=30:
    decision = "Shunn Good Load."

elif margin_percent >20:
    decision = " Good Load Kinda."

elif margin_percent >= 15:
    decision = "Think about it."

else:
   decision = "SKRRTT decline it." 

print("============================")
print("      APOLLO LOAD CHECK")
print("============================")
print("Revenue:                $", round(revenue, 2))
print("Carrier Cost:           $", round(carrier_cost, 2))
print("Gross Margin:           $", round(margin, 2))
print("Target Margin: $", round(target_margin, 2))
print("Above Target: $", round(above_target, 2)) 
print("Margin %:                ", round(margin_percent, 2), "%")
print("Revenue/Mile:           $", round(revenue_per_mile, 2))
print("Carrier/Mile:           $", round(carrier_per_mile, 2))
print("Margin/Mile:            $", round(margin_per_mile,2))
print("===========================")
print("Decision:", decision)

