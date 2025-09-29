def total_calc(billamount,tipPerc):
    total=billamount*(1+0.01*tipPerc)  
    #billamount+20% =150+30=180
    total=round(total,2)
#    rounded to only 2 decimals
    print(f"Please pay ${total}")

total_calc(150,20)