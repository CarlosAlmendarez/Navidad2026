"""Genera una carta por persona a partir de index.html (la carta genérica).

Uso: python3 generar.py
Crea <carpeta>/index.html para cada persona de CARTAS. Vuelve a correrlo
cada vez que cambies index.html o la lista.
"""
from html import escape
from pathlib import Path

RAIZ = Path(__file__).parent

# carpeta (parte del enlace), nombre en la carta, mensaje personal ("" = solo nombre)
CARTAS = [
    ("valeria", "Valeria", "Estoy muy emocionado de que vivamos juntos. Que nos llevemos increíble y que disfrutemos todas las locuras de la casa."),
    ("nyu", "Nyu", "Eres la más especial. Me siento muy conectado a ti y te quiero mucho."),
    ("oscar", "Oscar", "Te quiero mucho, amigo. Espero que nos procuremos más, y aprecio muchísimo que sigas conmigo."),
    ("josue", "Josué", "Nunca dejes la música ni el teatro, porque eres arte, amigo. Te quiero mucho."),
    ("antonio", "Antonio", "Eres de mis mejores amigos y soy feliz de verte con alguien, pero pase lo que pase siempre voy a querer verte bien."),
    ("mildred", "Mildred", "Sé que eres loquilla, y espero que ahora que vivamos juntos nos entendamos y compartamos la misma neurona otaku."),
    ("ximena", "Ximena", "Ahora que vives lejos es difícil vernos, pero ojalá pronto nos encontremos. Soy feliz de ver tus logros; gracias por compartirlos siempre."),
    ("sara", "Sara", "Eres la mejor maestra. Gracias por soportar mis cambios del último mes; te juro que te quiero mucho. Aprecio muchísimo lo dedicada y entregada que eres al arte. Eres la primera que me hace querer seguir descubriendo la música a través de mi voz."),
    ("magda", "Magda", "Feliz Navidad a ti y a bebé. Vas a ser la mejor mamá, y aquí estaremos para lo que necesites. Te quiero mucho, amiga."),
    ("lucero", "Lucero", "Soy feliz de verte crecer, y gracias por compartirnos siempre tu felicidad. Deseo lo mejor para ti y para Víctor. Te quiero y te aprecio mucho; vamos a estar más pendientes de procurarnos. Eres la mejor amiga."),
    ("diego", "Diego", "Hay que seguirle entrando a la música y a las trans. Eres el mejor cheto."),
    ("david", "David", "Te quiero mucho, eres mi mejor amigo y ojalá te guste esta carta pitera. Pero aprovecho para decirte lo mucho que te admiro por ser siempre tú, y espero poder verlo siempre de cerca. Te quiero mucho, Deiv; es más, te amo."),
    ("diana", "Diana", "Amiga, sé que casi no nos frecuentamos, pero quiero decirte que eres la mejoooor. Te admiro y aprecio cuando compartes pedacitos de tu vida. Soy tu fan, y ojalá pronto nos veamos."),
    ("jairo", "Jairo", "Jairo, eres el mejor, aunque no contestes. Agradezco tu amistad y de verdad quiero expresarte lo agradecido que estoy con la vida por cruzarme contigo. Te quiero muchísimo."),
    ("juan", "Juan", "Amigo, sé que casi no nos frecuentamos, pero cada tanto me acuerdo de ti. La música siempre me lleva a pensar que tengo ganas de irme un rato a echarme unas chelas contigo. Que pases unas felices fiestas."),
    ("cris-nate", "Cris Nate", "Amigo, sé que casi no hablamos, pero espero que te la pases de lo mejor en estas fiestas. Sigue haciendo música, nunca la dejes; yo seguiré siendo tu fan."),
    ("naomi", "Naomi", ""),
    ("carito", "Carito", ""),
    ("paquito", "Paquito", "Ya hay que armar la banda. Ahora sí nos vamos a ver más seguido, ya que vamos a vivir con la Mildred y la Vale. Cuídate mucho y pronto nos vemos. TKM, Paquito."),
    ("eder", "Eder", "Amigo, eres lo más chingón de la comedia. Mis respetos para tu arte, y espero que la sigas rompiendo. De verdad eres el mejor, Eder; gracias por tu amistad y por seguir por acá."),
    ("dani", "Dani", ""),
    ("nath", "Nath", ""),
    ("mi-bby", "mi bby",
     "Eres lo mejor de mi vida. Aunque a veces creas que me río de ti, soy feliz contigo. Agradezco cada momento contigo; amo crecer contigo y compartir esta vida juntos. A veces eres torpe, pero incluso en tus pequeños errores amo los detalles que logras entregarme con tus gestos, tus ruiditos, tu forma de reaccionar, enojarte, sonreír, abrazarme y besarme.\n"
     "Te amo, y aunque ahora esté escribiendo esto a un cuarto de distancia, espero que sientas lo especial que eres para mí.\n"
     "Tengamos una feliz Navidad, mi amor."),
]


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encontré exactamente una vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def main():
    base = (RAIZ / "index.html").read_text(encoding="utf-8")
    for carpeta, nombre, mensaje in CARTAS:
        n = escape(nombre)
        html = base
        html = reemplazar(html, 'href="styles.css"', 'href="../styles.css"')
        html = reemplazar(html, 'src="script.js"', 'src="../script.js"')
        html = reemplazar(html, "<title>Una piñata de Navidad para ti</title>",
                          f"<title>Una piñata de Navidad para {n}</title>")
        html = reemplazar(html, 'content="Una piñata de Navidad para ti"',
                          f'content="Una piñata de Navidad para {n}"')
        html = reemplazar(html, "<p>Hola, te tengo", f"<p>Hola, {n}, te tengo")
        if mensaje:
            parrafos = "\n      ".join(f"<p>{escape(p)}</p>" for p in mensaje.split("\n"))
            html = reemplazar(html, "<p>Te mando un abrazo navideño.</p>",
                              f"{parrafos}\n      <p>Te mando un abrazo navideño.</p>")
        destino = RAIZ / carpeta / "index.html"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(html, encoding="utf-8")
        print(f"{carpeta}/")


if __name__ == "__main__":
    main()
