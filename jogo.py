import pygame
import random


pygame.init()
pygame.mixer.init()
#screen = pygame.display.set_mode((640, 840))
clock = pygame.time.Clock()
pygame.display.set_caption("Imagem de Fundo no Pygame")
running = True
info = pygame.display.Info()
largura_tela = 640#info.current_w - 960
altura_tela = 740#info.current_h - 150


screen = pygame.display.set_mode((largura_tela, altura_tela))
font = pygame.font.Font(None, 48)
pontuação = 0
vida = 8
tempo = 0
tempo2 = 0


# def events():
#   for event in pygame.event.get():


#     t = event.type
#     if event.type == pygame.QUIT:
#       running = False
#     if event.type == pygame.K_UP:    
#       running = False
        # loop()
        # figura = pygame.Surface([245, 70]) # cria uma superfície quadrada com 30 pixels de lado
        # figura.fill((0, 0, 0)) # preenche a superfície com cor preta
        # screen.blit(figura, (197, 467))


def inicio(running_inicio,running_jogo, running_escolha):
   
   
    imagem_fundo = pygame.image.load('fundo/iniciar(3).png')
    imagem_fundo = pygame.transform.scale(imagem_fundo, (largura_tela, altura_tela+99))#640, 889
 # iniciar = pygame.image.load('fundo/INICIAR.png')
  #iniciar = pygame.transform.scale(iniciar, (245, 70))
  #screen.blit(iniciar, (197, 413))
    while running_inicio:
      screen.blit(imagem_fundo, (0, 0))
      for event in pygame.event.get():
        #print(event, "outronome")
        if event.type == pygame.QUIT:
          running_inicio = False
          running_escolha = False
          return running_inicio, running_jogo, False
     
     
      keys = pygame.key.get_pressed()
     
      if keys[pygame.K_SPACE]:
        escolha(running_jogo, running_inicio, running_escolha)
        esco = escolha(running_jogo, running_inicio, running_escolha)
        running_inicio = esco[2]
      if running_jogo:
        return running_inicio, running_jogo, True
     
      pygame.display.flip() # Desenha o quadro atual na tela
      clock.tick(60)
    return running_inicio, running_jogo, True


def escolha(running_jogo, running_inicio, running_escolha):


  imagem_fundo = pygame.image.load('fundo/3.png')
  imagem_fundo = pygame.transform.scale(imagem_fundo, (largura_tela, altura_tela+99))
  while running_escolha:
    screen.blit(imagem_fundo, (0, 0))
    for event in pygame.event.get():
        #print(event, "outronome")
        if event.type == pygame.QUIT:
          running_inicio = False
          return running_inicio, running_jogo, False
   
   


    keys = pygame.key.get_pressed()
 
    if keys[pygame.K_w]:
     
        running_escolha = False
        return running_inicio, running_jogo, False, running_escolha
    pygame.display.flip() # Desenha o quadro atual na tela
    clock.tick(60)
  return running_inicio, running_jogo, True, running_escolha
   


poux = largura_tela // 2
class pou(pygame.sprite.Sprite):
  def __init__(self):
   
    pygame.sprite.Sprite.__init__(self)
    personagem = pygame.image.load(f"fundo/pou.png").convert_alpha()
    personagem = pygame.transform.scale(personagem, (240,240))
    self.img = personagem
    self.rect = personagem.get_rect()
    self.rect.topleft = ((poux), (altura_tela - 240))
   
   
  def mover(self):
   
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
      self.rect.x -= 10
     
    if keys[pygame.K_RIGHT]:
      self.rect.x += 10


  def colisão(self):
    if self.rect.x >= (largura_tela - 240):
      self.rect.x = largura_tela - 241
    if self.rect.x <= 0:
      self.rect.x = 1
     
 
   
class comidasprite(pygame.sprite.Sprite):
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    comidas = [
         "fundo/comida.png",
         "fundo/comida (3).png" ,
         "fundo/comida (2).png" ,
         "fundo/comida (4).png",
         "fundo/comida (5).png",
         "fundo/comida (6).png"


      ]
    self.comidas = pygame.image.load(random.choice(comidas)).convert_alpha()
    self.comidas = pygame.transform.scale(self.comidas, (100,100))
    self.comida = self.comidas
    self.rect = self.comida.get_rect()
    self.lugaraleatoriox = random.randint(0, largura_tela - 100)
    self.rect.x = self.lugaraleatoriox
    self.rect.y = 0
    self.velocidade = 4
    # ======
    # self.comidas2 = pygame.image.load(random.choice(comidas)).convert_alpha()
    # self.comidas2 = pygame.transform.scale(self.comidas2, (100,100))
    # self.comida2 = self.comidas2
    # self.rect2 = self.comida2.get_rect()
    # self.lugaraleatoriox2 = random.randint(0, largura_tela - 100)
    # self.rect2.x = self.lugaraleatoriox2
    # self.rect2.y = 0
   
    # ======
  def update(self):
    self.rect.y += self.velocidade
    # if pontuação >= 20:
    #   self.rect2.y += self.velocidade + 2


  def desenhar(self, screen):
   
    # if pontuação >= 0:
    screen.blit(self.comida, self.rect)
    # if pontuação >= 20:
    #   screen.blit(self.comida2, self.rect2)


 
class comidasprite2(pygame.sprite.Sprite):
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    comidas = [
         "fundo/comida.png",
         "fundo/comida (3).png" ,
         "fundo/comida (2).png" ,
         "fundo/comida (4).png",
         "fundo/comida (5).png",
         "fundo/comida (6).png",


      ]
   
    self.velocidade = 4
    # ======
    self.comidas = pygame.image.load(random.choice(comidas)).convert_alpha()
    self.comidas = pygame.transform.scale(self.comidas, (100,100))
    self.comida = self.comidas
    self.rect = self.comida.get_rect()
    self.lugaraleatoriox = random.randint(0, largura_tela - 100)
    self.rect.x = self.lugaraleatoriox
    self.rect.y = 0
   
    # ======
  def update(self):
   
   
    self.rect.y += self.velocidade + 1


  def desenhar(self, screen):
      screen.blit(self.comida, self.rect)


class comidasprite3(pygame.sprite.Sprite):
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    comidas = [
         "fundo/comida.png",
         "fundo/comida (3).png" ,
         "fundo/comida (2).png" ,
         "fundo/comida (4).png",
         "fundo/comida (5).png",
         "fundo/comida (6).png",


      ]
   
    self.velocidade = 4
    # ======
    self.comidas = pygame.image.load(random.choice(comidas)).convert_alpha()
    self.comidas = pygame.transform.scale(self.comidas, (100,100))
    self.comida = self.comidas
    self.rect = self.comida.get_rect()
    self.lugaraleatoriox = random.randint(0, largura_tela - 100)
    self.rect.x = self.lugaraleatoriox
    self.rect.y = 0
   
    # ======
  def update(self):
   
   
    self.rect.y += self.velocidade + 2


  def desenhar(self, screen):
      screen.blit(self.comida, self.rect)


class comidasprite4(pygame.sprite.Sprite):
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    comidas = [
         "fundo/comida.png",
         "fundo/comida (3).png" ,
         "fundo/comida (2).png" ,
         "fundo/comida (4).png",
         "fundo/comida (5).png",
         "fundo/comida (6).png",


      ]
    self.comidas = pygame.image.load(random.choice(comidas)).convert_alpha()
    self.comidas = pygame.transform.scale(self.comidas, (100,100))
    self.comida = self.comidas
    self.rect = self.comida.get_rect()
    self.lugaraleatoriox = random.randint(0, largura_tela - 100)
    self.rect.x = self.lugaraleatoriox
    self.rect.y = 0
    self.velocidade = 4
    # ======
    # self.comidas2 = pygame.image.load(random.choice(comidas)).convert_alpha()
    # self.comidas2 = pygame.transform.scale(self.comidas2, (100,100))
    # self.comida2 = self.comidas2
    # self.rect2 = self.comida2.get_rect()
    # self.lugaraleatoriox2 = random.randint(0, largura_tela - 100)
    # self.rect2.x = self.lugaraleatoriox2
    # self.rect2.y = 0
   
    # ======
  def update(self):
    self.rect.y += self.velocidade
    # if pontuação >= 20:
    #   self.rect2.y += self.velocidade + 2


  def desenhar(self, screen):
   
    # if pontuação >= 0:
    screen.blit(self.comida, self.rect)
    # if pontuação >= 20:
    #   screen.blit(self.comida2, self.rect2)


 
class comidasprite5(pygame.sprite.Sprite):
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    comidas = [
         "fundo/comida.png",
         "fundo/comida (3).png" ,
         "fundo/comida (2).png" ,
         "fundo/comida (4).png",
         "fundo/comida (5).png",
         "fundo/comida (6).png",


      ]
   
    self.velocidade = 4
    # ======
    self.comidas = pygame.image.load(random.choice(comidas)).convert_alpha()
    self.comidas = pygame.transform.scale(self.comidas, (100,100))
    self.comida = self.comidas
    self.rect = self.comida.get_rect()
    self.lugaraleatoriox = random.randint(0, largura_tela - 100)
    self.rect.x = self.lugaraleatoriox
    self.rect.y = 0
   
    # ======
  def update(self):
   
   
    self.rect.y += self.velocidade + 1


  def desenhar(self, screen):
      screen.blit(self.comida, self.rect)


class comidasprite6(pygame.sprite.Sprite):
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    comidas = [
         "fundo/comida.png",
         "fundo/comida (3).png" ,
         "fundo/comida (2).png" ,
         "fundo/comida (4).png",
         "fundo/comida (5).png",
         "fundo/comida (6).png",


      ]
   
    self.velocidade = 4
    # ======
    self.comidas = pygame.image.load(random.choice(comidas)).convert_alpha()
    self.comidas = pygame.transform.scale(self.comidas, (100,100))
    self.comida = self.comidas
    self.rect = self.comida.get_rect()
    self.lugaraleatoriox = random.randint(0, largura_tela - 100)
    self.rect.x = self.lugaraleatoriox
    self.rect.y = 0
   
    # ======
  def update(self):
   
   
    self.rect.y += self.velocidade + 2


  def desenhar(self, screen):
      screen.blit(self.comida, self.rect)


class naocomidasprite(pygame.sprite.Sprite):
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    naocomidas = [
         "fundo/naocomida.png",
         "fundo/naocomida (3).png" ,
         "fundo/naocomida (2).png"
      ]
   
    self.velocidade = 3
    # ======
    z = 65
    if pontuação >= 2000:
      z = 100
    self.naocomidas = pygame.image.load(random.choice(naocomidas)).convert_alpha()
    self.naocomidas = pygame.transform.scale(self.naocomidas, (z,z))
    self.naocomida = self.naocomidas
    self.rect = self.naocomida.get_rect()
    self.lugaraleatoriox = random.randint(0, largura_tela - z)
    self.rect.x = self.lugaraleatoriox
    self.rect.y = 0
   
    # ======
  def update(self):
   
   
      self.rect.y += self.velocidade + 2
      #print(f"tempo:{tempo}")


  def desenhar(self, screen):
   
      screen.blit(self.naocomida, self.rect)


class naocomidasprite2(pygame.sprite.Sprite):
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    naocomidas = [
         "fundo/naocomida.png",
         "fundo/naocomida (3).png" ,
         "fundo/naocomida (2).png"
      ]
   
    self.velocidade = 3
    # ======
    z = 65
    if pontuação >= 2000:
      z = 100
    self.naocomidas = pygame.image.load(random.choice(naocomidas)).convert_alpha()
    self.naocomidas = pygame.transform.scale(self.naocomidas, (z,z))
    self.naocomida = self.naocomidas
    self.rect = self.naocomida.get_rect()
    self.lugaraleatoriox = random.randint(0, largura_tela - z)
    self.rect.x = self.lugaraleatoriox
    self.rect.y = 0
   
    # ======
  def update(self):
   
   
      self.rect.y += self.velocidade + 2
      #print(f"tempo:{tempo}")


  def desenhar(self, screen):
   
      screen.blit(self.naocomida, self.rect)
class naocomidasprite3(pygame.sprite.Sprite):
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    naocomidas = [
         "fundo/naocomida.png",
         "fundo/naocomida (3).png" ,
         "fundo/naocomida (2).png"
      ]
   
    self.velocidade = 3
    # ======
    z = 65
    if pontuação >= 2000:
      z = 100
    self.naocomidas = pygame.image.load(random.choice(naocomidas)).convert_alpha()
    self.naocomidas = pygame.transform.scale(self.naocomidas, (z,z))
    self.naocomida = self.naocomidas
    self.rect = self.naocomida.get_rect()
    self.lugaraleatoriox = random.randint(0, largura_tela - z)
    self.rect.x = self.lugaraleatoriox
    self.rect.y = 0
   
    # ======
  def update(self):
   
   
      self.rect.y += self.velocidade + 2
      #print(f"tempo:{tempo}")


  def desenhar(self, screen):
   
      screen.blit(self.naocomida, self.rect)
     






personagem = pou()
comida = comidasprite()
comida2 = comidasprite2()
comida3 = comidasprite3()
comida4 = comidasprite4()
comida5 = comidasprite5()
comida6 = comidasprite6()
naocomida = naocomidasprite()
naocomida2 = naocomidasprite2()
naocomida3 = naocomidasprite3()




def loop(running_jogo):
  vivo = True
  pygame.mixer.music.load("musica/musica.mp3")
  pygame.mixer.music.play(-1)
  pygame.mixer.music.set_volume(0.6)
  nha =  pygame.mixer.Sound("musica/nha.mp3")
  nha.set_volume(0.9)
  hum =  pygame.mixer.Sound("musica/huh.mp3")
  hum.set_volume(0.5)


  while running_jogo:
    while vivo:
      global comida, comida2, comida3,comida4, comida5, comida6,naocomida, naocomida2, naocomida3, pontuação, vida, poux, tempo, tempo2, p
      for event in pygame.event.get():
        # print(event, "mais um nome")
        if event.type == pygame.QUIT:
          return running_jogo, False
      imagem_jogo = pygame.image.load('fundo/4.png')
      imagem_jogo = pygame.transform.scale(imagem_jogo, (largura_tela, altura_tela+99))#640, 889
      screen.blit(imagem_jogo, (0, 0))
     
     


     
      # if personagem_rect.colliderect(cereja_rect):
      #   if cereja_rect.x == 10:
      #     cereja_rect.topleft = (500, 500)
      #   else:
      #     cereja_rect.topleft = (10, 10)
      textoscore = font.render(f"Score: {pontuação}", True, (255,255,255))
      screen.blit(textoscore, (10,10))
      fonter = pygame.font.Font(None, 24)
      textovida = fonter.render(f"vida: {vida}", True, (255,255,255))
      screen.blit(textovida, (10,48))
     
     
      tempo+= 1
      tempo2+= 1
      personagem.mover()
      screen.blit(personagem.img, personagem.rect)
      personagem.colisão()


      comida.update()
      comida.desenhar(screen)
      if pontuação >= 0:
        comida2.update()
        comida2.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida2 = comidasprite2()
          pontuação -= 1
          vida -= 1
      if pontuação >= 50:
        comida3.update()
        comida3.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida3 = comidasprite3()
          pontuação -= 1
          vida -= 1
      if pontuação >= 500:
        comida4.update()
        comida4.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida4 = comidasprite4()
          pontuação -= 1
          vida -= 1
      if pontuação >= 700:
        comida5.update()
        comida5.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida5 = comidasprite5()
          pontuação -= 1
          vida -= 1
      if pontuação >= 1000:
        comida6.update()
        comida6.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida6 = comidasprite6()
          pontuação -= 1
          vida -= 1
      if pontuação >= 0 :
        if tempo >= 600:
          naocomida.update()
          naocomida.desenhar(screen )
       
       
        if naocomida.rect.y > altura_tela:
          naocomida = naocomidasprite()
          pontuação += 1
          tempo = 0
      if pontuação >= 1000 :
        if tempo >= 1000:
          naocomida2.update()
          naocomida2.desenhar(screen )
       
       
        if naocomida2.rect.y > altura_tela:
          naocomida2 = naocomidasprite2()
          pontuação += 1
          tempo = 0
      if pontuação >= 2000 :
        if tempo >= 1500:
          naocomida3.update()
          naocomida3.desenhar(screen )
       
       
        if naocomida3.rect.y > altura_tela:
          naocomida3 = naocomidasprite3()
          pontuação += 1
          tempo = 0
         


     
     
      if comida.rect.y > altura_tela:
        comida = comidasprite()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida.rect):
        comida = comidasprite()
        pontuação += 3
     
      if comida2.rect.y > altura_tela:
        comida2 = comidasprite2()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida2.rect):
        comida2 = comidasprite2()
        pontuação += 3
     
      if comida3.rect.y > altura_tela:
        comida3 = comidasprite3()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida3.rect):
        comida3 = comidasprite3()
        pontuação += 3


      if comida4.rect.y > altura_tela:
        comida4 = comidasprite4()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida4.rect):
        comida4 = comidasprite4()
        pontuação += 3


      if comida5.rect.y > altura_tela:
        comida5 = comidasprite5()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida5.rect):
        comida5 = comidasprite5()
        pontuação += 3


      if comida6.rect.y > altura_tela:
        comida6 = comidasprite6()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida6.rect):
        comida6 = comidasprite6()
        pontuação += 3
      if naocomida.rect.y > altura_tela:
        naocomida = naocomidasprite()
        pontuação += 1
       
      if personagem.rect.colliderect(naocomida.rect):
        naocomida = naocomidasprite()
        vida -= 1
        tempo = 0
       
        nha.play()
        #print(vida)


      if naocomida2.rect.y > altura_tela:
        naocomida2 = naocomidasprite2()
        pontuação += 1
       
      if personagem.rect.colliderect(naocomida2.rect):
        naocomida2 = naocomidasprite2()
        vida -= 1
        tempo = 0
        nha.play()
        #print(vida)


      if naocomida3.rect.y > altura_tela:
        naocomida3 = naocomidasprite3()
        pontuação += 1
       
      if personagem.rect.colliderect(naocomida3.rect):
        naocomida3 = naocomidasprite3()
        vida -= 1
        tempo = 0
        nha.play()
        #print(vida)
     
     
      # tela morte
      keys = pygame.key.get_pressed()
      if keys[pygame.K_UP]:
        vivo = False
      if vida <= 0:
        vivo = False
     
      pygame.display.flip() # Desenha o quadro atual na tela
      clock.tick(60)
   
    # =========================================================================


    while not vivo:
     
      pygame.mixer.music.load("musica/musica.mp3")# pra não tocar a musica na tela de morte
      pygame.mixer.music.play(-1)# pra não tocar a musica na tela de morte
      pygame.mixer.music.set_volume(0.5) # pra não tocar a musica na tela de morte
      for event in pygame.event.get():
        # print(event, "mais um nome")
        if event.type == pygame.QUIT:
          return running_jogo, False
     
      imagem_morte = pygame.image.load('fundo/morte (2).png')
      imagem_morte = pygame.transform.scale(imagem_morte, (largura_tela, altura_tela+99))#640, 889
      screen.blit(imagem_morte, (0, 0))
      texto = font.render(f"Seus pontos: {pontuação}", True, (255,255,255))
      x = ( largura_tela // 2) - texto.get_width() // 2
      y = ( altura_tela // 2) - texto.get_height() // 2
      screen.blit(texto, (x,y))
       #tela morte =====================
      keys = pygame.key.get_pressed()
      if keys[pygame.K_SPACE]:
        vivo = True
        vida = 8
        pontuação = 0
        #poux = largura_tela // 2
        #print(poux)
      pygame.display.flip() # Desenha o quadro atual na tela
      clock.tick(60)
   
    pygame.display.flip() # Desenha o quadro atual na tela
    clock.tick(60)
  return running_jogo, True
 
 


 
def main(running_inicio,running_jogo, running_escolha):
 
  running_inicial = inicio(running_inicio,running_jogo, running_escolha)
  running_personagem = escolha(running_jogo, running_inicio, running_escolha)
  running_inicio = running_inicial[0]
  running_jogo = running_personagem[0]
  lop = loop(running_jogo)
  running_jogo = lop[0]
  if running_inicial[2] == False or lop[1] == False:
    running = False
  else:
    running = True
  return running_inicio, running_jogo, running, running_escolha


running_inicio = True
running_jogo = False
running_escolha = True


while running:
 
  for event in pygame.event.get():
    # print(event, "nome")
    if event.type == pygame.QUIT:
      running = False
   
  screen.fill((255,255,255)) # apaga o quadro atual
 
  running2 = main(running_inicio,running_jogo, running_escolha)
  running_inicio= running2[0]
  running_jogo = running2[1]
  if running2[2] == False:
    running = running2[2]
 


 
  pygame.display.flip() # Desenha o quadro atual na tela
  clock.tick(60)
pygame.quit()






#43, 65, 87
#76 = "98"
#personagem = 43
#personage = pygame.image.load(f'fundo/{personagem}.png')

