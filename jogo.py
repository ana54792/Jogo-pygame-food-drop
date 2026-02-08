import pygame
import random
import sys

pygame.init()
pygame.mixer.init()

clock = pygame.time.Clock()
pygame.display.set_caption("Imagem de Fundo no Pygame")
running = True
info = pygame.display.Info()
largura_tela = 640
altura_tela = 740

screen = pygame.display.set_mode((largura_tela, altura_tela))
font = pygame.font.Font(None, 48)
pontuação = 0
vida = 8
tempo = 0
tempo2 = 0
escolh =0
personagem = None
fundo = None
la = largura_tela // 2
al = altura_tela // 2
def inicio(running_inicio,running_jogo, running_escolha):
    global escolh
    
    imagem_fundo = pygame.image.load('fundo/1.png')
    imagem_fundo = pygame.transform.scale(imagem_fundo, (largura_tela, altura_tela+99))
    botao = pygame.image.load(f"fundo/INICIAR1.png").convert_alpha()
    botao = pygame.transform.scale(botao, (200,90))
    rect_botao = botao.get_rect()
    rect_botao.topleft = (220,al)

    while running_inicio == True:
      screen.blit(imagem_fundo, (0, 0))
      screen.blit(botao, (rect_botao))
      
      for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
          running_escolha = False
          
          running_inicio = False
          return False, False, False, None, running_escolha
        if event.type == pygame.MOUSEBUTTONDOWN:
          if rect_botao.collidepoint(event.pos):
            
            running_inicio = False
            return False, True, True, escolh, running_escolha
            
      pygame.display.flip() 
      clock.tick(60)
    return running_inicio, running_jogo, True, escolh, running_escolha

def escolha(running_jogo, running_inicio, running_escolha):
  global escolh, personagem
  imagem_fundo = pygame.image.load('fundo/3.png')
  imagem_fundo = pygame.transform.scale(imagem_fundo, (largura_tela, altura_tela+99))
  imgperso1 = pygame.image.load(f"fundo/pou.png").convert_alpha()
  imgperso1 = pygame.transform.scale(imgperso1, (200,200))
  rect1 = imgperso1.get_rect()
  rect1.topleft = (100,210)
  imgperso2 = pygame.image.load(f"fundo/personagem (2).png").convert_alpha()
  imgperso2 = pygame.transform.scale(imgperso2, (200,200))
  rect2 = imgperso2.get_rect()
  rect2.topleft = (335, 225)
  imgperso3 = pygame.image.load(f"fundo/personagem (3).png").convert_alpha()
  imgperso3 = pygame.transform.scale(imgperso3, (200,200))
  rect3 = imgperso3.get_rect()
  rect3.topleft = (100, 420)
  imgperso4 = pygame.image.load(f"fundo/personagem (5).png").convert_alpha()
  imgperso4 = pygame.transform.scale(imgperso4, (200,200))
  rect4 = imgperso4.get_rect()
  rect4.topleft = (335, 425)
 
  
  while running_escolha:
    screen.blit(imagem_fundo, (0, 0))
    screen.blit(imgperso1, (rect1))
    screen.blit(imgperso2, (rect2))
    screen.blit(imgperso3, (rect3))
    screen.blit(imgperso4, (rect4))
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
          running_inicio = False

          return running_inicio, running_jogo, False, escolh
        if event.type == pygame.MOUSEBUTTONDOWN:
                if rect1.collidepoint(event.pos):
                    escolh = 0
                    personagem = pou()           
                    return running_inicio, running_jogo, False, running_escolha, escolh

                if rect2.collidepoint(event.pos):
                    escolh = 1
                    personagem = Hellokitty()    
                    return running_inicio, running_jogo, False, running_escolha, escolh
                if rect3.collidepoint(event.pos):
                    escolh = 2
                    personagem = Kirby()    
                    return running_inicio, running_jogo, False, running_escolha, escolh
                if rect4.collidepoint(event.pos):
                    escolh = 3
                    personagem = Gumball()    
                    return running_inicio, running_jogo, False, running_escolha, escolh

    
    
  
    pygame.display.flip() 
    clock.tick(60)
  return running_inicio, running_jogo, True, running_escolha, escolh
    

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
class Hellokitty(pygame.sprite.Sprite):
  def __init__(self):
   
    pygame.sprite.Sprite.__init__(self)
    personagem = pygame.image.load(f"fundo/personagem (2).png").convert_alpha()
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

class Kirby(pygame.sprite.Sprite):
  def __init__(self):
   
    pygame.sprite.Sprite.__init__(self)
    personagem = pygame.image.load(f"fundo/personagem (3).png").convert_alpha()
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

class Gumball(pygame.sprite.Sprite):
  def __init__(self):
   
    pygame.sprite.Sprite.__init__(self)
    personagem = pygame.image.load(f"fundo/personagem (5).png").convert_alpha()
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
         "fundo/comida (6).png",
         "fundo/comida (7).png",
         "fundo/comida (9).png"
      ]
    self.comidas = pygame.image.load(random.choice(comidas)).convert_alpha()
    self.comidas = pygame.transform.scale(self.comidas, (100,100))
    self.comida = self.comidas
    self.rect = self.comida.get_rect()
    self.lugaraleatoriox = random.randint(0, largura_tela - 100) 
    self.rect.x = self.lugaraleatoriox
    self.rect.y = 0
    self.velocidade = 5
  
  def update(self):
    self.rect.y += self.velocidade
    
  def desenhar(self, screen):
    
    
    screen.blit(self.comida, self.rect)


 

class naocomidasprite(pygame.sprite.Sprite):
  def __init__(self):
    pygame.sprite.Sprite.__init__(self)
    naocomidas = [
         "fundo/naocomida.png",
         "fundo/naocomida (3).png" ,
         "fundo/naocomida (2).png" ,
         "fundo/naocomida (4).png" ,
         "fundo/naocomida (5).png" ,
         "fundo/naocomida (6).png" 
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
      

  def desenhar(self, screen):
    
      screen.blit(self.naocomida, self.rect)

   



if escolh == 0:
  personagem = pou()
if escolh == 1:
  personagem = Hellokitty()
comida = comidasprite()
comida2 = comidasprite()
comida3 = comidasprite()
comida4 = comidasprite()
comida5 = comidasprite()
comida6 = comidasprite()
comida7 = comidasprite()
comida8 = comidasprite()
naocomida = naocomidasprite()
naocomida2 = naocomidasprite()
naocomida3 = naocomidasprite()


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
        
        if event.type == pygame.QUIT:
          return running_jogo, False
      if escolh == 0:
        fundo = "fundo/4.png"
      if escolh == 1:
        fundo = "fundo/5.png"
      if escolh == 2:
        fundo = "fundo/9.png"
      if escolh == 3:
        fundo = "fundo/7.png"

      imagem_jogo = pygame.image.load(fundo)
      imagem_jogo = pygame.transform.scale(imagem_jogo, (largura_tela, altura_tela+99))
      screen.blit(imagem_jogo, (0, 0))
      
      
      textoscore = font.render(f"Score: {pontuação}", True, (255,255,255))
      screen.blit(textoscore, (10,10))
      fonter = pygame.font.Font(None, 24)
      textovida = fonter.render(f"Vidas: {vida}", True, (255,255,255))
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
          comida2 = comidasprite()
          pontuação -= 1
          vida -= 1
      if pontuação >= 50:
        comida3.update()
        comida3.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida3 = comidasprite()
          pontuação -= 1
          vida -= 1
      if pontuação >= 500:
        comida4.update()
        comida4.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida4 = comidasprite()
          pontuação -= 1
          vida -= 1
      if pontuação >= 700:
        comida5.update()
        comida5.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida5 = comidasprite()
          pontuação -= 1
          vida -= 1
      if pontuação >= 1000:
        comida6.update()
        comida6.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida6 = comidasprite()
          pontuação -= 1
          vida -= 1
      if pontuação >= 2500:
        comida7.update()
        comida7.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida7 = comidasprite()
          pontuação -= 1
          vida -= 1
      if pontuação >= 4000:
        comida8.update()
        comida8.desenhar(screen)
        if comida.rect.y > altura_tela:
          comida8 = comidasprite()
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
          naocomida2 = naocomidasprite()
          pontuação += 1
          tempo = 0
      if pontuação >= 2000 :
        if tempo >= 1500:
          naocomida3.update()
          naocomida3.desenhar(screen )
        
        
        if naocomida3.rect.y > altura_tela:
          naocomida3 = naocomidasprite()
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
        comida2 = comidasprite()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida2.rect):
        comida2 = comidasprite()
        pontuação += 3
      
      if comida3.rect.y > altura_tela:
        comida3 = comidasprite()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida3.rect):
        comida3 = comidasprite()
        pontuação += 3

      if comida4.rect.y > altura_tela:
        comida4 = comidasprite()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida4.rect):
        comida4 = comidasprite()
        pontuação += 3

      if comida5.rect.y > altura_tela:
        comida5 = comidasprite()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida5.rect):
        comida5 = comidasprite()
        pontuação += 3

      if comida6.rect.y > altura_tela:
        comida6 = comidasprite()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida6.rect):
        comida6 = comidasprite()
        pontuação += 3

      if comida7.rect.y > altura_tela:
        comida7 = comidasprite()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida7.rect):
        comida7 = comidasprite()
        pontuação += 3

      if comida8.rect.y > altura_tela:
        comida8 = comidasprite()
        pontuação -= 1
        vida -= 1
        hum.play()
      if personagem.rect.colliderect(comida8.rect):
        comida8 = comidasprite()
        pontuação += 3
      
      if naocomida.rect.y > altura_tela:
        naocomida = naocomidasprite()
        pontuação += 1       
      if personagem.rect.colliderect(naocomida.rect):
        naocomida = naocomidasprite()
        vida -= 1
        tempo = 0
        
        nha.play()
        

      if naocomida2.rect.y > altura_tela:
        naocomida2 = naocomidasprite()
        pontuação += 1    
      if personagem.rect.colliderect(naocomida2.rect):
        naocomida2 = naocomidasprite()
        vida -= 1
        tempo = 0
        nha.play()
        

      if naocomida3.rect.y > altura_tela:
        naocomida3 = naocomidasprite()
        pontuação += 1        
      if personagem.rect.colliderect(naocomida3.rect):
        naocomida3 = naocomidasprite()
        vida -= 1
        tempo = 0
        nha.play()
        
      
      
      # tela morte
      
      if vida <= 0:
        vivo = False
      
      pygame.display.flip() 
      clock.tick(60)
    
    # =========================================================================

    while not vivo:
      
      pygame.mixer.music.pause()
      for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
          return running_jogo, False
        if event.type == pygame.MOUSEBUTTONDOWN:
          if rect_botaor.collidepoint(event.pos):
            vivo = True
            vida = 8
            pontuação = 0
            pygame.mixer.music.unpause()
      botaor = pygame.image.load(f"fundo/reiniciar.png").convert_alpha()
      botaor = pygame.transform.scale(botaor, (200,90))
      rect_botaor = botaor.get_rect()
      rect_botaor.topleft = (220,(al + 50))

      imagem_morte = pygame.image.load('fundo/8.png')
      imagem_morte = pygame.transform.scale(imagem_morte, (largura_tela, altura_tela+99))
      screen.blit(imagem_morte, (0, 0))
      screen.blit(botaor, (rect_botaor))
      texto = font.render(f"Seus pontos: {pontuação}", True, (255,255,255))
      x = ( largura_tela // 2) - texto.get_width() // 2
      y = ( altura_tela // 2) - texto.get_height() // 2
      screen.blit(texto, (x,y))
      
      pygame.display.flip() 
      clock.tick(60)
    
    pygame.display.flip() 
    clock.tick(60)
  return running_jogo, True
  
  

  
def main(running_inicio,running_jogo, running_escolha):
  
  running_inicial = inicio(running_inicio,running_jogo, running_escolha)
  
  running_escolha= running_inicial[4]
  running_personagem = escolha(running_jogo, running_inicio, running_escolha)
  running_inicio = running_inicial[0]
  running_jogo = running_personagem[0]
  running_escolha = running_personagem[3]
  if running_inicial[1] == False:
    running_jogo =  False
  lop = loop(running_jogo)
  running_jogo = lop[0]
  if running_inicial[2] == False or lop[1] == False or running_inicial[1] == False:
    running = False
  else:
    running = True
  return running_inicio, running_jogo, running, running_escolha

running_inicio = True
running_jogo = False
running_escolha = True

while running:
  
  for event in pygame.event.get():
    
    if event.type == pygame.QUIT:
      running = False
    
  screen.fill((255,255,255)) 
  
  running2 = main(running_inicio,running_jogo, running_escolha)
  running_inicio= running2[0]
  running_jogo = running2[1]
  if running2[2] == False:
    running = running2[2]
  if running2[3] == False:
    running = False
  
  

  
  pygame.display.flip() 
  clock.tick(60)
pygame.quit()