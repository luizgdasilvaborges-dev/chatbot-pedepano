'''computador = ["Xeon - x99 com 32GB de memória Ram","Dell 16GB de Memória Ram","GTX 1650 com 16 GB de memória Ram","Lenovo Loq Basic"];
with open ('pc_alunos.txt','w') as arquivo:
    for i in computador:
        arquivo.write(i +"\n")
    arquivo.write("Forma de Pagamento: débito")
        
with open('pc_alunos.txt','a') as arquivo:
    arquivo.write("\n"+"Samsung A100")
with open('pc_alunos.txt','r') as arquivo:
    for i in arquivo:
        print(i)'''
produtos = [
    "Camisa preta" "119.90",
    "Camisa branca" "169.00",
    "Calça de linho" " 250.00",
    "Calça jeans" " 300.00",
    "Boné new era" " 100.00",
    "Boné adidas" " 50.00",
    "Sapato social" " 150.00",
    "Tenis" " 160.00",
    "Bermuda listrada" " 90.99",
    "Bermuda basica" " 90.99"
    ];
with open("comprovante.txt","w") as arquivo:
    for i in produtos:
        arquivo.write(i +"\n")
    arquivo.write("Forma de Pagamento: débito")
