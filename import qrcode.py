import qrcode

imagem = qrcode.make("http://pedepano.com/")
imagem.save("primeiro_qrcode.jpg")