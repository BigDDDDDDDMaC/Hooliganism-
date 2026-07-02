revenue = float(input("Revenue: $")) 
carrier_cost = float(input("Carrier Cost: $")) 


margin = revenue - carrier_cost 
margin_percent = (margin / revenue) *100

target_margin = revenue * 0.20
above_target = margin - target_margin

print("Target Margin: $", round(target_margin, 2))
print("Above Target: $", round(above_target, 2)) 
 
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
print("Margin %:                ", round(margin_percent, 2), "%")
print("===========================")
print("Decision:", decision)

