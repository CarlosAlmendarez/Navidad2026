const tarjeta = document.getElementById('tarjeta');
const pegar = document.getElementById('pegar');
const abrir = document.getElementById('abrir');
const repetir = document.getElementById('repetir');
const carta = document.querySelector('.carta');
const tituloCarta = document.getElementById('titulo-carta');

const ANCHO = 390;
const ALTO_MINIMO = 700;
const TEXTOS_BOTON = ['Pégale a la piñata', '¡Otra vez!', '¡El último golpe!'];

// Escala el lienzo para que quepa completo en cualquier pantalla.
function ajustarPantalla() {
  const ancho = document.documentElement.clientWidth;
  const alto = window.innerHeight;
  const escala = Math.min(ancho / ANCHO, alto / ALTO_MINIMO);
  document.documentElement.style.setProperty('--escala', escala);
  document.documentElement.style.setProperty('--alto', `${alto / escala}px`);
}

function mostrar(paso, golpes) {
  tarjeta.dataset.paso = paso;
  tarjeta.dataset.golpes = golpes;
  pegar.textContent = TEXTOS_BOTON[golpes];
}

pegar.addEventListener('click', () => {
  const golpes = Number(tarjeta.dataset.golpes);
  if (golpes < TEXTOS_BOTON.length - 1) {
    mostrar('pinata', golpes + 1);
    return;
  }
  mostrar('rota', golpes);
  abrir.focus({ preventScroll: true });
});

abrir.addEventListener('click', () => {
  carta.scrollTop = 0;
  mostrar('carta', Number(tarjeta.dataset.golpes));
  tituloCarta.focus({ preventScroll: true });
});

repetir.addEventListener('click', () => {
  mostrar('pinata', 0);
  pegar.focus({ preventScroll: true });
});

window.addEventListener('resize', ajustarPantalla);
ajustarPantalla();
