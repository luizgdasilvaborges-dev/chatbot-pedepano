import fretelojaroupa
bairro = None
total_compra = 0.0
produtos = [
    "1 - Camisas",
    "2 - Calças",
    "3 - Boné",
    "4 - Sapatos",
    "5 - Bermudas",
    "6 - Voltar"
]
precos = {
    "Camisa preta": "119.90",
    "Camisa branca": "169.00",
    "Calça de linho": " 250.00",
    "Calça jeans": " 300.00",
    "Boné new era": " 100.00",
    "Boné adidas": " 50.00",
    "Sapato social": " 150.00",
    "Tenis": " 160.00",
    "Bermuda listrada": " 90.99",
    "Bermuda basica": " 90.99",
}
carrinho = []
while True:
    try:
        print("=====   PÉ DE PANO   =====\n")
        print("1 - Comprar\n2 - Carrinho\n3 - Calcular frete\n4 - Suporte tecnico\n5 - Finalizar Compra\n6 - Sair")
        opcao = int(input("Digite uma opção:"))
        if opcao == 1:
            while True:
                if opcao == 1:
                    print("======== Catálago de categorias ========\n")
                    for i in produtos:
                        print(i)
                    escolha_produto = int(input("escolha seu produto:"))
                    if escolha_produto == 1:
                        chaves1 = ['Camisa preta']
                        chaves = ['Camisa branca']
                        qualcamisa = int(input("Qual camisa você deseja comprar?\n \n1- Camisa preta\n2- Camisa branca")) 
                        quantidade = int(input("Digite a quantidade: "))
                        valor_total = quantidade *  119.90
                        total_compra = total_compra + valor_total
                        carrinho.append("Camisa Preta" + f" - R$ {precos['Camisa preta']}")
                        print(f"O total parcial da compra é de R${total_compra:.2f}")
                        print(f"Você pagará R${valor_total} desse produto")
                        if qualcamisa == 1: 
                            for i in carrinho:
                                print(i)
                        elif qualcamisa == 2: 
                            valor_total = quantidade *  169.00
                            total_compra = total_compra + valor_total
                            carrinho.append("Camisa branca" + f" - R$ {precos['Camisa branca']}")
                            print(f"O total parcial da compra é de R${total_compra:.2f}")
                            print(f"Você pagará R${valor_total} desse produto")
                            for i in chaves:
                                    print(i , ":", precos[i])
                        else:
                            print("Produto inexistente! Escolha uma das opções a baixo!")
                    elif escolha_produto == 2:
                        chaves2 = ['Calça de linho'] 
                        chaves3 = ['Calça jeans'] 
                        qualcalca = int(input("Qual calça você deseja comprar?\n1- Calça de linho\n 2- Calça jeans")) 
                        quantidade = int(input("Digite a quantidade: "))
                        valor_total = quantidade *  250.00
                        total_compra = total_compra + valor_total
                        carrinho.append("Calça de linho" + f" - R$ {precos['Calça de linho']}")
                        print(f"O total parcial da compra é de R${total_compra:.2f}")
                        print(f"Você pagará R${valor_total} desse produto")
                        if qualcalca == 1:    
                            for i in chaves2:
                                print(i , ":", precos[i]) 
                        elif qualcalca == 2: 
                            valor_total = quantidade *  300.00
                            total_compra = total_compra + valor_total
                            carrinho.append("Calça jeans" + f" - R$ {precos['Calça jeans']}")
                            print(f"O total parcial da compra é de R${total_compra:.2f}")
                            print(f"Você pagará R${valor_total} desse produto")
                            for i in chaves3:
                                print(i , ":", precos[i])
                        else:
                            print("Produto inexistente! Escolha uma das opções a baixo!")

                    elif escolha_produto == 3:
                        chaves4 = ['Boné new era'] 
                        chaves5 = ['Boné adidas']
                        qualbone = int(input("Qual boné você deseja comprar?\n1- Boné new era\n 2- Boné adidas")) 
                        quantidade = int(input("Digite a quantidade: "))
                        if qualbone == 1:
                                valor_total = quantidade * 100.00
                                total_compra = total_compra + valor_total
                                carrinho.append("Boné new era" + f" - R$ {precos['Boné new era']}")
                                print(f"O total parcial da compra é de R${total_compra:.2f}")
                                print(f"Você pagará R${valor_total} desse produto")
                                for i in chaves4:
                                    print(i , ":", precos[i]) 
                        elif qualbone == 2:
                            valor_total = quantidade *  50.00
                            total_compra = total_compra + valor_total
                            carrinho.append("Boné adidas" + f" - R$ {precos['Boné adidas']}")
                            print(f"O total parcial da compra é de R${total_compra:.2f}")
                            print(f"Você pagará R${valor_total} desse produto")
                            for i in chaves5:
                                print(i , ":", precos[i]) 
                        else:
                            print("Produto inexistente! Escolha uma das opções a baixo!")    

                    elif escolha_produto == 4:
                        chaves6 = ['Sapato social'] 
                        chaves7 = ['Tenis']
                        qualtenis = int(input("Qual Tenis você deseja comprar?\n1- Sapato social\n 2- Tenis"))
                        quantidade = int(input("Digite a quantidade: ")) 
                        if qualtenis == 1:
                            valor_total = quantidade *  150.00
                            total_compra = total_compra + valor_total
                            carrinho.append("Sapato social" + f" - R$ {precos['Sapato social']}")
                            print(f"O total parcial da compra é de R${total_compra:.2f}")
                            print(f"Você pagará R${valor_total} desse produto")
                            for i in chaves6:
                                print(i , ":", precos[i]) 
                        elif qualtenis == 2:
                                valor_total = quantidade *  160.00
                                total_compra = total_compra + valor_total
                                carrinho.append("Tenis" + f" - R$ {precos['Tenis']}")
                                print(f"O total parcial da compra é de R${total_compra:.2f}")
                                print(f"Você pagará R${valor_total} desse produto")
                                for i in chaves7:
                                    print(i , ":", precos[i])
                        else:
                            print("Produto inexistente! Escolha uma das opções a baixo!")       
            
                    elif escolha_produto == 5:
                        chaves8 = ['Bermuda listrada'] 
                        chaves9 = ['Bermuda basica']
                        qualbermuda = int(input("Qual Bermuda você deseja comprar?\n1- Bermuda listrada\n 2- Bermuda basica")) 
                        quantidade = int(input("Digite a quantidade: ")) 
                        if qualbermuda == 1: 
                            valor_total = quantidade *  90.99
                            total_compra = total_compra + valor_total
                            carrinho.append("Bermuda listrada" + f" - R$ {precos['Bermuda listrada']}")
                            print(f"O total parcial da compra é de R${total_compra:.2f}")
                            print(f"Você pagará R${valor_total} desse produto")
                            for i in chaves8:
                                print(i , ":", precos[i]) 
                        elif qualbermuda == 2: 
                            valor_total = quantidade *  90.99
                            total_compra = total_compra + valor_total
                            carrinho.append("Bermuda basica" + f" - R$ {precos['Bermuda basica']}")
                            print(f"O total parcial da compra é de R${total_compra:.2f}")
                            print(f"Você pagará R${valor_total} desse produto")
                            for i in chaves9:
                                print(i , ":", precos[i]) 
                        else:
                            print("Produto inexistente! Escolha uma das opções a baixo!")
                    elif escolha_produto == 6:
                        break                    
        elif opcao == 2: 
            for i in carrinho:
                print (i)
                print (f"Seu total é de R${total_compra}")
                limpar = int(input("Deseja limpar carrinho\n1 - Sim\n2 - Não\n"))
                if limpar == 1:
                    total_compra=0
                    carrinho.clear()
                    print("Carrinho Vazio")
                    break
                else:
                    print("Continuando a compra!")
                    break
        elif opcao == 3:
            qualbairro = str(input("Digite seu bairro: ")) 
            bairro = fretelojaroupa.frete(qualbairro)
            if bairro == False:
                print("Não entregamos nesse bairro")
            else:
                print("R$",bairro)
                
        elif opcao == 4:
            suporte = str(input("Relate seu problema:"))
            print("Informe seu telefone para entrarmos em contato")
            telefone = int(input("Digite seu telefone:"))
            print("A equipe especializada ira entrar em contato")

            with open(f"{telefone}.txt","w") as arquivo:
                arquivo.write("Telefone: "+str(telefone)+"\n"+"Problema: "+suporte)
            print("Avalie nosso atendimento")
            avaliacao = int(input("Avalie entre   ✯ 1 á 5:"))
            print("Volte sempre")

        elif opcao == 5:
            if bairro is None:
                print("Você precisa calcular o frete primeiro. Para finalizar a compra, precisamos do seu bairro para calcular o frete.") 
                qualbairro = str(input("Digite seu bairro: ")) 
                bairro = fretelojaroupa.frete(qualbairro)
                if bairro == False:
                    print("Não entregamos nesse bairro")
                else:
                    print("R$",bairro)
            else:
                print(bairro)
                valor_frete = fretelojaroupa.frete(qualbairro)
            for i in carrinho:
                print(i)
            print(f"Seu total é de R$ {total_compra:.2f}")
            valor_frete = fretelojaroupa.frete(qualbairro)
            total_compra = total_compra+valor_frete 
            print(f"Seu total com o frete é de R$ {total_compra:.2f}")
            print("1 - PIX\n2 - Crédito\n3 - Débito")
            oppagamento = int(input("Escolha uma opção de pagamento"))
            if oppagamento == 1:
                print("Chave pix: pedepano.com@gmail.com")
                print("Acesse o link para gerar QRCODE")
                print("https://kommodo.ai/i/Kv9A4KzAH2b6kuEKfGU0")
                total_compra = 0
                with open("comprovante.txt","w") as arquivo:
                    for i in produtos:
                        arquivo.write(i +"\n")
                    arquivo.write("Forma de Pagamento: pix")
                    carrinho.clear()
                    #break   
            elif oppagamento == 2:
                    print("Insira seu cartão de Crédito")
                    print("Pagamento aprovado com sucesso!")
                    total_compra = 0
                    with open("comprovante.txt","w") as arquivo:
                        for i in produtos:
                            arquivo.write(i +"\n")
                        arquivo.write("Forma de Pagamento: pix")
                    carrinho.clear()
                    #break
            elif oppagamento == 3:
                    print("Insira seu cartão de Débito")
                    print("Pagamento aprovado com sucesso!")
                    total_compra = 0
                    with open("comprovante.txt","w") as arquivo:
                        for i in produtos:
                            arquivo.write(i +"\n")
                        arquivo.write("Forma de Pagamento: pix")
                    carrinho.clear()
                    #break
            else:
                print("Opção de pagamento inválida!")
                break                  
        elif opcao == 6:
            print("Obrigado por utilizar nossos serviços! Esperamos contar com você novamente!")
            break
        else:
            invalida =print("opção inválida! escolha uma das opções abaixo!")
    except ValueError:
        print("Digite apenas números!")
    

