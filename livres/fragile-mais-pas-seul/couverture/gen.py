# Génère plat1.html, plat4.html et couverture-complete.html. DOS = épaisseur du dos en mm.
DOS = 10
P1 = '''<div class="abs p1" style="left:{x}mm;top:0">
 <img src="images/jeune-priere.jpg" alt="">
 <div class="abs voile"></div>
 <div class="t aut" style="top:12mm">Kouadio Koffi Elisée</div>
 <div class="t titre" style="top:160mm">FRAGILE,</div>
 <div class="t titre2" style="top:180mm">mais pas seul</div>
 <div class="abs filet" style="left:75mm;top:197mm;width:20mm"></div>
 <div class="t ss" style="top:202mm">Ce que David, Daniel, ses trois amis et Joseph<br>ont à dire au jeune d’aujourd’hui</div>
 <div class="t aut" style="top:224mm;font-size:7.5pt;color:#c9bda6;letter-spacing:0.28em">Lettres d’un moniteur</div>
</div>'''
P4 = '''<div class="abs p4" style="left:0;top:0">
 <div class="abs bande"><img src="images/deux-sur-banc.jpg" alt=""><div class="abs fondu"></div></div>
 <div class="abs etiq" style="left:18mm;top:58mm">À propos du livre</div>
 <p class="abs accroche" style="left:18mm;top:66mm;width:134mm">Ange a seize ans. Le jour où son oncle revient d’Europe, son père présente fièrement chacun de ses enfants. Lui reste derrière la maison, à surveiller le feu. Personne ne l’appelle.</p>
 <div class="abs resume" style="left:18mm;top:100mm;width:134mm">
  <p>Ce livre est écrit pour toi, si tu te sens oublié chez toi, incompris par les adultes, seul face à la pression de l’école, de la rue, de l’argent facile ou de ceux qui abusent de leur pouvoir. À travers l’histoire de David, de Daniel et de ses trois amis, et de Joseph, des jeunes qui ont connu le rejet, l’exil et la trahison, tu découvriras que ce que tu vis ne te définit pas, et que Dieu ne t’a jamais perdu de vue.</p>
 </div>
 <p class="abs promesse" style="left:18mm;top:146mm;width:134mm">Tu es fragile, mais tu n’es pas seul.</p>
 <div class="abs bandeau"></div>
 <div class="abs photo" style="left:18mm;top:178mm"><img src="auteur-photo.png" alt="Kouadio Koffi Elisée"></div>
 <div class="abs bio" style="left:54mm;top:177mm;width:98mm"><p class="etiq" style="margin:0 0 1.8mm 0">L’auteur</p><p>Kouadio Koffi Elisée est moniteur auprès des jeunes depuis de nombreuses années, et il l’est toujours. Il encadre aujourd’hui la classe A7, la classe de sortie de son église, où se retrouvent des jeunes de 17 à 25 ans. Il est l’auteur de plusieurs ouvrages de l’École des Disciples, dont « Faire des disciples et des familles à l’image de Christ » et « La Loi de la Semence et de la Récolte ». Il est marié à Koffi Assena Grâce, épouse Kouadio.</p></div>
 <div class="abs mentions" style="left:18mm;top:222mm;width:80mm">Photos de couverture : Freepik<br>Citations bibliques : Louis Segond (1910)</div>
 <div class="abs isbn" style="left:116mm;top:216mm;width:36mm;height:18mm">ISBN<br>et code-barres<br>(à venir)</div>
</div>'''
DOSH = '''<div class="abs dos" style="left:170mm;top:0;width:{d}mm;height:240mm"><div class="vert"><span class="d-titre">FRAGILE, <i>mais pas seul</i></span><span class="d-aut">Kouadio Koffi Elisée</span></div></div>'''
def page(w, body):
    return f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"><style>@page{{size:{w}mm 240mm;margin:0}}</style></head><body><div class="feuille" style="width:{w}mm">{body}</div></body></html>'
open('plat1.html','w').write(page(170, P1.format(x=0)))
open('plat4.html','w').write(page(170, P4))
open('couverture-complete.html','w').write(page(340+DOS, P4 + DOSH.format(d=DOS) + P1.format(x=170+DOS)))
