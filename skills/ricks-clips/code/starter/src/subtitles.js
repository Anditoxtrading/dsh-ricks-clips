// subtitles.js — Subtítulos palabra por palabra.
// [RICKS-MEDIDO] Blanco, negrita, contorno negro, abajo al centro
// (borde superior ~68% de la altura), altura ~3% del cuadro,
// 1-3 palabras por chunk (1: 66%, 2: 32%, 3: 2%), cambio SECO sin
// animación, presentes el 100% del tiempo. Nunca más de 3 palabras.
// [ANDY] estilo 1: mayúsculas, sin puntuación, pop 130%->100% en 120 ms.

// Agrupa palabras con timestamps en chunks de 1-3 palabras.
// words: [{ word, start, end }] desde words.json (tiempos reales).
// No parte una frase por la mitad de un sintagma si puede evitarse:
// prefiere cortar después de puntuación o antes de una preposición.
export function chunkWords(words, maxWords = 3) {
  const chunks = [];
  let cur = [];
  for (const w of words) {
    cur.push(w);
    const endsSentence = /[.!?,:;]$/.test(w.word);
    if (cur.length >= maxWords || (endsSentence && cur.length >= 1)) {
      chunks.push(finish(cur));
      cur = [];
    }
  }
  if (cur.length) chunks.push(finish(cur));
  return chunks;
}

function finish(ws) {
  return {
    text: ws.map((w) => w.word).join(' '),
    t0: ws[0].start,
    t1: ws[ws.length - 1].end,
    words: ws.length,
  };
}

// Estilo de dibujo del chunk. En Ricks el cambio es seco: el chunk
// aparece a tamaño completo en el fotograma de su t0, sin rampa.
// En estilo 1 [ANDY] hay pop 130%->100% en 120 ms.
export const SUBTITLE_STYLE = {
  font: 'bold, sans-serif',
  color: '#ffffff',
  outline: '#000000',
  outlinePxAt1080: 4,
  topFraction: 0.68, // borde superior del texto
  capHeightFraction: 0.03,
  popMs: 0, // 0 = cambio seco (Ricks); 120 = estilo 1 [ANDY]
};
