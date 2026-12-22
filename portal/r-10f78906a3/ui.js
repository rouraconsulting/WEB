// Piezas de interfaz. Todo el texto se inserta como texto, nunca como HTML.
export const $ = (s, d = document) => d.querySelector(s);
export function h(tag, at, ...hijos) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(at || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else if (k === 'clase') e.className = v;
    else if (k === 'valor') e.value = v;
    else if (k === 'ancho') e.style.width = v;
    else if (['checked', 'disabled', 'hidden', 'multiple', 'required', 'selected', 'open'].includes(k)) e[k] = !!v;
    else e.setAttribute(k, v === true ? '' : v);
  }
  pon(e, ...hijos); return e;
}
export function pon(e, ...hijos) {
  for (const x of hijos.flat(9)) if (x != null && x !== false && x !== '') e.append(x instanceof Node ? x : String(x));
  return e;
}
export const vacia = (e, ...hijos) => { e.textContent = ''; return pon(e, ...hijos); };
export function aviso(t, mal) {
  const a = h('div', { clase: 'aviso' + (mal ? ' mal' : '') }, t); $('#avisos').append(a); setTimeout(() => a.remove(), mal ? 8000 : 4000);
}
const ERR = {
  sin_permiso: 'No tienes permiso para hacer esto.', solo_lectura: 'Tu acceso es de solo lectura.', solo_responsable: 'Solo la persona responsable de tu empresa puede hacerlo.',
  solo_consultor: 'Solo Roura Consulting puede hacerlo.', solo_cliente: 'Esta decisión corresponde al cliente.', encargo_cerrado: 'El encargo está cerrado: puedes consultar y descargar, pero no cambiar nada.',
  encargo_archivado: 'Este encargo ya se borró.', formulario_cerrado: 'Este cuestionario ya está entregado. Si hay que cambiar algo, pídelo con un mensaje.', documentacion_cerrada: 'Todavía no se pueden subir documentos: primero firmamos la confidencialidad.',
  tipo_no_admitido: 'Ese tipo de archivo no se admite. Usa PDF, Office, CSV, texto, imagen o ZIP.', demasiado_largo: 'El texto es demasiado largo (máximo 4.000 caracteres).', demasiados_archivos: 'Has llegado al límite de archivos de hoy. Escríbenos si necesitas más.',
  sin_espacio: 'El encargo ha llegado al límite de 2 GB. Escríbenos.', solicitud_cerrada: 'Ese documento ya está dado por bueno.', no_llego: 'El archivo no llegó a guardarse. Vuelve a subirlo.', conflicto_bnp: 'No podemos dar acceso a personas del grupo BNP Paribas por conflicto de interés.',
  es_consultor: 'Ese correo es de Roura Consulting.', ya_existe: 'Esa persona ya tiene acceso.', demasiadas_personas: 'Como máximo, 12 personas por encargo.', faltan_comprobaciones: 'Faltan comprobaciones por confirmar.', falta_comentario: 'Explica qué hay que cambiar.',
  entidad_repetida: 'Ese banco ya está en la lista.', entidad_con_historial: 'Tiene envíos registrados. Márcalo como «Ya no es cliente» en lugar de eliminarlo.', conflicto_bnp_entidad: 'Es del grupo BNP Paribas: hay conflicto de interés y no se puede dar de alta.', fechas_no_validas: 'Revisa las fechas: el envío no puede ser futuro ni la respuesta anterior al envío.',
  quedan_archivos: 'Quedan archivos por borrar. Vuelve a intentarlo.', preguntas_no_validas: 'No he podido leer las preguntas.', no_procede: 'Eso no se puede hacer en el estado actual.', demasiados_mensajes: 'Demasiados mensajes seguidos. Espera unos minutos.', no_existe: 'No se ha encontrado. Recarga la página.' };
export function textoError(e) {
  const m = String(e?.message || e || '');
  const k = Object.keys(ERR).filter(k => m.includes(k)).sort((a, b) => b.length - a.length)[0]; if (k) return ERR[k];
  if (/row-level security|permission denied|42501/.test(m)) return ERR.sin_permiso;
  if (/fetch|network|Load failed/i.test(m)) return 'No hay conexión. Lo que ya estaba guardado sigue guardado; vuelve a intentarlo.';
  if (/JWT|session|401/i.test(m)) return 'Tu sesión ha caducado. Vuelve a entrar.';
  if (/mime|exceeded|too large|413/i.test(m)) return 'El archivo no se admite o supera los 50 MB.';
  if (/check constraint|invalid input|violates/i.test(m)) return 'Revisa los datos: hay algún campo vacío, demasiado largo o con un formato que no vale.';
  return 'No se ha podido completar. Vuelve a intentarlo.';
}
// Ejecuta algo con el botón bloqueado y enseña el error si falla.
export async function hacer(b, f, bien) {
  if (b?.disabled) return; if (b) { b.disabled = true; b.setAttribute('aria-busy', 'true'); }
  try { const r = await f(); if (bien) aviso(bien); return r ?? true; }
  catch (e) { console.warn(e); aviso(textoError(e), true); return false; }
  finally { if (b) { b.disabled = false; b.removeAttribute('aria-busy'); } }
}
export const btn = (t, f, clase = '', at = {}) => { const b = h('button', { type: 'button', clase: 'b ' + clase, ...at }, t); b.addEventListener('click', ev => f(b, ev)); return b; };
let nid = 0;
export function campo(et, c, ayuda) {
  const id = c.id || 'c' + ++nid; c.id = id; const a = ayuda && h('span', { clase: 'ay', id: id + 'a' }, ayuda); if (a) c.setAttribute('aria-describedby', id + 'a');
  return h('div', { clase: 'campo' }, h('label', { for: id }, et), a, c);
}
export const entrada = (at = {}) => h('input', { type: 'text', autocomplete: 'off', ...at });
export const area = (at = {}) => h('textarea', { rows: 4, ...at });
export const elige = (ops, v, at = {}) => { const s = h('select', at, ops.map(o => { const [a, b] = Array.isArray(o) ? o : [o, o]; return h('option', { value: a }, b); })); s.value = v ?? ''; return s; };
export const casilla = (t, v, f) => { const c = h('input', { type: 'checkbox', checked: v, onchange: () => f && f(c.checked) }); const l = h('label', { clase: 'cas' }, c, h('span', {}, t)); l.c = c; return l; };
export function ventana(titulo, cuerpo, pies = [], ancha) {
  const d = h('dialog', { clase: ancha ? 'ancha' : '', 'aria-label': titulo });
  const cerrar = () => { d.close(); }; d.addEventListener('close', () => d.remove());
  pon(d, h('div', { clase: 'vt' }, h('h2', {}, titulo), btn('Cerrar', cerrar, 'txt')), h('div', { clase: 'vc' }, cuerpo), pies.length ? h('div', { clase: 'vp' }, pies.map(p => p(cerrar))) : null);
  document.body.append(d); d.showModal(); d.cerrar = cerrar; return d;
}
export const confirma = (titulo, texto, accion, f, peligro) => ventana(titulo, h('p', {}, texto), [c => btn('Cancelar', c, 'sec'), c => btn(accion, async b => { if (await hacer(b, f)) c(); }, peligro ? 'pel' : '')]);
export const et = (t, tipo = '') => h('span', { clase: 'et ' + tipo }, t);
export const nada = (t, s, ...x) => h('div', { clase: 'nada' }, h('p', {}, h('b', {}, t)), s && h('p', {}, s), x);
export const barra = (v, et2) => h('div', { clase: 'barra', role: 'progressbar', 'aria-valuenow': Math.round(v * 100), 'aria-valuemin': 0, 'aria-valuemax': 100, 'aria-label': et2 || 'Avance' }, h('i', { ancho: Math.round(v * 100) + '%' }));
export const tabla = (cab, filas) => h('div', { clase: 'tw' }, h('table', {}, h('thead', {}, h('tr', {}, cab.map(c => h('th', { scope: 'col' }, c)))), h('tbody', {}, filas.map(f => h('tr', {}, f.map((c, i) => h('td', { 'data-t': typeof cab[i] === 'string' ? cab[i] : '' }, c)))))));
const Z = 'Europe/Madrid';
const dia = x => /^\d{4}-\d\d-\d\d$/.test(x) ? new Date(x + 'T12:00:00Z') : new Date(x);
export const fecha = x => x ? new Intl.DateTimeFormat('es-ES', { day: 'numeric', month: 'short', year: 'numeric', timeZone: Z }).format(dia(x)) : '';
export const fechaHora = x => x ? new Intl.DateTimeFormat('es-ES', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit', timeZone: Z }).format(dia(x)) : '';
export const hoy = () => new Intl.DateTimeFormat('en-CA', { timeZone: Z }).format(new Date());
export const dias = x => Math.round((new Date(x + 'T12:00:00Z') - new Date(hoy() + 'T12:00:00Z')) / 864e5);
export const plazo = x => { if (!x) return ''; const n = dias(x); return n < 0 ? `venció hace ${-n} ${n === -1 ? 'día' : 'días'}` : n === 0 ? 'vence hoy' : n === 1 ? 'vence mañana' : n < 15 ? `quedan ${n} días` : 'hasta el ' + fecha(x); };
export const peso = n => n < 1e6 ? Math.max(1, Math.round(n / 1e3)) + ' KB' : (n / 1e6).toFixed(1).replace('.', ',') + ' MB';
export async function copiar(t, m = 'Copiado.') { try { await navigator.clipboard.writeText(t); aviso(m); } catch { ventana('Copia este texto', area({ valor: t, rows: 12, readonly: true })); } }
export function guardaArchivo(nombre, texto, tipo = 'application/json') { const u = URL.createObjectURL(new Blob([texto], { type: tipo })); const a = h('a', { href: u, download: nombre }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 5000); }
