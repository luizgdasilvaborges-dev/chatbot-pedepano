
def frete(bairro):
    if(bairro == "meireles" or bairro == "aldeota" or bairro == "varjota"):
        frete = 25
        return frete
    
    elif(bairro == "cidade dos Funcionarios" or bairro == "cidade 2000" or bairro == "cocó"):
        frete = 40
        return frete
    elif(bairro == "aerolandia" or bairro == "centro" or bairro == "castelão"):
        frete = 70
        return frete
    elif(bairro == "pirambu" or bairro == "tamatanduba" or bairro == "antonio bezerra" ):
        frete = 150
        return frete 
    else: 
        return False
