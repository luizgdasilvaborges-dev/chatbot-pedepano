import os 
if os.path.exists("produtos_celulares.txt"): 
   os.remove("produtos_celulares.txt")
else: 
   print("O arquivo não existe")
#  celulares = {"Iphone 15","samsung a26","iphone XR","Iphone 13","Iphone SE","samsung s20"} 
# with open('produtos_celulares.txt','w') as arquivo: 
#    for i in celulares: 
#         arquivo.write(i+"\n")  

# #Acrescenta um item ao arquivo
# with open('produtos_celulares.txt','a') as arquivo: 
#     arquivo.write("Samsung a14") 
# #Lê o meu arquivo e imprime as informações dentro dele
# with open ('produtos_celulares.txt','r') as arquivo: 
#     for i in arquivo: 
#         print(i) 
# with open ('produtos_celulares.txt','r+') as arquivo: 
#    for i in arquivo: 
#       print(i)  
#    novo_celular = input("Digite o modelo do celular") 
#    arquivo.write("\n",novo_celular)
#    print(arquivo)  

