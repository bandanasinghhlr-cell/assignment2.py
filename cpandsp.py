cp=float("100")
sp=float("150")

if sp>cp:
    profit=sp-cp
    profit_percentage=(profit/cp)*100

    print("profit=",profit)
    print("profit percentage=",profit_percentage,"%")

elif c_p>s_p:
    loss=cp-sp
    loss_percentage=(loss/cp)*100  

    print("loss=",loss)
    print("loss percentage=",loss_percentage,"%")

else:
    print("no profit no loss")