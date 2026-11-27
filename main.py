#FARM HARVEST CALCULATOR
field1 = 120 
field2 = 85 
field3 = 150 
field4 = 95 
field5 = 110 

#calculate
total = field1 + field2 + field3 + field4 + field5
average = total / 5 

print("total harvest:", total," kgs")
print("average per field:", average, "kgs")

#price per kg is 150
price_per_kg = 150
earnings = total * price_per_kg

print("total earnings:", earnings,"shillings")

#pack the harvest in bags of 25kg per bag 
bag = total // 25
leftover = total % 25 

print("full bags packed:",bag)
print("leftover grain:", leftover, " kgs")

#compare this years harvest with last years 
last_year = 500 
print("Better than last year?:",total > last_year)
print("same as last year?:",total == last_year)
print("at least as good?:", total >= last_year)

#a bonas field(30 kgs more)
total += 30 

#subtract 15kg for planting next season
total -= 15

print("after seed reserve:",total, "kg")

#final amont of bags after adjustments 
bag = total // 25 
print("final bags packed:",bag)