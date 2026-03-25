import sys
import json
from typing import Tuple
import os
import shutil
import qrcode # install: pip install "qrcode[pil]"
from PIL import Image, ImageDraw, ImageFont

#update feito por Bernardo Matos | github: BartSOS


def ensureLenQrsisCorrect(json : json):
    realLen = len(json)

    if (realLen != int(realLen["quant_qrs"])):
        raise Exception("exists an qr with quant_qrs wrong")

def ensureIdIsSorted(json : json): # coloca no json o id do qr code. É usado para colocar o nome de cada arquivo;
    i = 1
    for qr in json:
        qr["id"] = i
        i += 1

def ensureExisteValidator(json : json):  #provavelmente o app usa essa validação
    for qr in json:
        if (qr["validacao"] != "@PETEngComp"):
            raise Exception("qr missing correct validator")
            
def cleanPathOutuput(output : str):
    if os.path.exists(output): 
        shutil.rmtree(output) #função para remover um diretório


def criaPathOutput(output : str): #cria a pasta para guardar os qrs
    try:
        os.mkdir(output)
    except OSError:
        pass


def calculaAlturaLarguraTxt(draw, texto : str, font): #pensei que iria precisar usar
    #para deixar o txt centralizado
    left, top, right, bottom = draw.textbbox(xy=(0,0), text=texto, font= font)
    return (top - bottom, right - left)
    

def desenhaTxtEmImg(img : Image, texto: str,  width : int, height : int, space_height : int = 0, color : int = "black"):
    draw = ImageDraw.Draw(img) #como colocar um pincel numa img
    
    try: #tenta carregar uma fonte de txt
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 60)
    except:
        font = ImageFont.load_default()

    pos_x = width // 2  #posicoes da ancora do txt
    pos_y = height + space_height

    draw.text((pos_x, pos_y), texto, fill=color, align="center", font=font, anchor="mb", stroke_width=0)

def criaQrCodeComLegenda(gson : json): 
    img_qr_code = qrcode.make(json.dumps(gson)).get_image()  #gera o qr code

    espaco_text = 300

    img_final = Image.new("RGB", (img_qr_code.width, img_qr_code.height + espaco_text), "white")
    img_final.paste(img_qr_code, (0, 0))

    desenhaTxtEmImg(img_final, f"{gson['id']} - {gson['lugar']}", img_final.width, espaco_text, img_qr_code.height)

    return img_final

#############   int main () #############
if __name__ == '__main__':
    if (len(sys.argv) < 2): #o código precisa do json pra funcionar;
        print("usage: python3 script.py <qrs.json>\nFaltou usar como argumento o arquivo json para criar as imagens")
        exit(1)

    output = './qrs/'
    path = sys.argv[1]

    cleanPathOutuput(output)
    criaPathOutput(output)

    with open(path, "r") as file:
        data = json.load(file)

        ensureIdIsSorted(data) #coloca id
        ensureExisteValidator(data) #valida

        for qr in data:
            img = criaQrCodeComLegenda(qr)
            img.save(f"{output}{qr['id']}.png") #salva na pasta cada imagem gerado
