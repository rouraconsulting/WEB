import { h, pon, vacia, $, btn, campo, entrada, aviso, hacer, textoError, nada, casilla, ventana } from './ui.js';
import { sb, listo, rpc, encargo as cargaEncargo } from './api.js';
import { VERSION_CONDICIONES, MINUTOS_INACTIVIDAD, URL_API, CLAVE_PUBLICA } from './config.js';
import * as V from './vistas.js';
import * as C from './consultor.js';
import * as G from './global.js';
if (self !== top) { document.documentElement.textContent = ''; throw new Error('No se permite incrustar el portal.'); }
if (location.protocol === 'http:' && !['127.0.0.1', 'localhost'].includes(location.hostname)) { location.replace('https://' + location.host + location.pathname); throw new Error('El portal solo funciona con https.'); }
const app = $('#app');
// Aquí se entra con código. Si alguien llega con un enlace de acceso, se borra de la dirección y se anula esa sesión.
let conEnlace = false;
function limpiaEnlace() {
  const p = new URLSearchParams(location.hash.slice(1)), t = p.get('access_token'); if (!t && !p.has('error_code') && !p.has('error_description')) return false;
  conEnlace = true; history.replaceState(null, '', location.pathname);
  if (t) fetch(URL_API + '/auth/v1/logout?scope=local', { method: 'POST', headers: { apikey: CLAVE_PUBLICA, Authorization: 'Bearer ' + t } }).catch(() => {});
  return true;
}
limpiaEnlace();
export const S = { yo: null, id: null, E: null, G: null, comoCliente: false };
export const esCons = () => !!S.yo?.consultor && !S.comoCliente;
export const miembro = () => S.E?.miembros.find(m => m.email === S.yo.email);
export const puedeEscribir = () => S.E && !['cerrado', 'archivado'].includes(S.E.e.estado) && (S.yo.consultor || miembro()?.rol !== 'lector');
export const esResp = () => !S.yo.consultor && miembro()?.rol === 'responsable';
export const ir = r => { if (location.hash === '#' + r) pinta(); else location.hash = r; };

// ---------- acceso
const marco = (t, ...x) => vacia(app, h('main', { clase: 'puerta' }, h('img', { src: '/assets/img/roura-consulting-horizontal-color.svg', alt: 'Roura Consulting', width: 170, height: 32 }), h('h1', {}, t), x));
function forma(f, ...x) { const e = h('form', { novalidate: true, onsubmit: ev => { ev.preventDefault(); f($('button[type=submit]', e)); } }, x); return e; }
const enviar = t => h('button', { type: 'submit', clase: 'b' }, t);
function pideCorreo() {
  const c = entrada({ type: 'email', autocomplete: 'email', required: true, inputmode: 'email' });
  marco('Portal de clientes', conEnlace && h('p', { clase: 'nota', role: 'status' }, 'Los enlaces del correo no sirven para entrar: aquí se entra con un código. Pide uno nuevo.'), h('p', {}, 'Entra con el correo que nos diste. Te enviaremos un código de un solo uso; no hay contraseñas.'),
    forma(async b => {
      const m = c.value.trim().toLowerCase(); if (!/^\S+@\S+\.\S+$/.test(m)) return aviso('Escribe un correo válido.', true);
      b.disabled = true; const { error } = await sb.auth.signInWithOtp({ email: m, options: { shouldCreateUser: true } }); b.disabled = false;
      if (error && error.status === 429) return aviso('Ya te hemos enviado un código hace poco. Espera un minuto antes de pedir otro.', true);
      if (error && !error.status) return aviso(textoError(error), true);
      if (error && error.status >= 500) { console.warn(error); return aviso('Ahora mismo no podemos enviar el código. Inténtalo en unos minutos o escríbenos.', true); }
      pideCodigo(m); // Mismo mensaje exista o no la invitación.
    }, campo('Correo de trabajo', c), enviar('Enviar código')),
    h('p', { clase: 'ay' }, 'Solo se entra por invitación. ¿No te llega el código? Mira en correo no deseado o escribe a hola@rouraconsulting.es.'));
  c.focus();
}
function pideCodigo(m) {
  const c = entrada({ inputmode: 'numeric', autocomplete: 'one-time-code', maxlength: 10, clase: 'cod' });
  marco('Escribe el código', h('p', {}, 'Si ', h('b', {}, m), ' tiene acceso, recibirás un código en unos segundos. No lo compartas con nadie: nunca te lo pediremos.'),
    forma(async b => {
      const t = c.value.replace(/\D/g, ''); if (t.length < 6) return aviso('El código tiene al menos 6 cifras.', true);
      b.disabled = true; const { error } = await sb.auth.verifyOtp({ email: m, token: t, type: 'email' }); b.disabled = false;
      if (error) { c.value = ''; c.focus(); return aviso(error.status === 429 ? 'Demasiados intentos. Espera unos minutos.' : 'El código no es correcto o ha caducado.', true); }
      arranca();
    }, campo('Código', c), enviar('Entrar')), btn('Usar otro correo o pedir otro código', pideCorreo, 'txt'));
  c.focus();
}
const nivel = async () => (await sb.auth.mfa.getAuthenticatorAssuranceLevel()).data;
async function pideMfa() {
  const { data, error } = await sb.auth.mfa.listFactors(); if (error) throw error;
  const f = data.totp.find(x => x.status === 'verified'); const c = entrada({ inputmode: 'numeric', autocomplete: 'one-time-code', maxlength: 6, clase: 'cod' });
  let id = f?.id, extra = null;
  if (!f) {
    for (const x of data.all.filter(x => x.status === 'unverified')) await sb.auth.mfa.unenroll({ factorId: x.id });
    const r = await sb.auth.mfa.enroll({ factorType: 'totp', friendlyName: 'Principal', issuer: 'Roura Consulting' }); if (r.error) throw r.error; id = r.data.id;
    const qr = r.data.totp.qr_code;
    extra = [h('ol', {}, h('li', {}, 'Abre tu aplicación de códigos: Google Authenticator, Microsoft Authenticator, 1Password u otra.'), h('li', {}, 'Escanea este código o escribe la clave a mano.'), h('li', {}, 'Escribe las 6 cifras que aparecen.')),
      h('img', { clase: 'qr', src: qr.startsWith('data:') ? qr : 'data:image/svg+xml;utf-8,' + encodeURIComponent(qr), alt: 'Código QR para la aplicación de doble factor', width: 180, height: 180 }), h('p', { clase: 'ay' }, 'Clave manual: ', h('code', {}, r.data.totp.secret))];
  }
  marco(f ? 'Doble factor' : 'Activa el doble factor', h('p', {}, f ? 'Escribe el código de 6 cifras de tu aplicación.' : 'En el portal hay contratos y documentos de seguridad. Por eso pedimos un segundo paso además del correo. Solo se configura una vez.'), extra,
    forma(async b => {
      b.disabled = true; const { error } = await sb.auth.mfa.challengeAndVerify({ factorId: id, code: c.value.replace(/\D/g, '') }); b.disabled = false;
      if (error) { c.value = ''; c.focus(); return aviso('El código no es correcto. Comprueba que la hora del móvil sea automática.', true); }
      arranca();
    }, campo('Código de la aplicación', c), enviar(f ? 'Entrar' : 'Activar y entrar')), btn('Salir', salir, 'txt'), f && h('p', { clase: 'ay' }, '¿Has cambiado de móvil? Escribe a hola@rouraconsulting.es y te ayudamos a configurarlo de nuevo.'));
  c.focus();
}
export async function salir() { try { await sb.auth.signOut({ scope: 'local' }); } catch {} sessionStorage.clear(); S.yo = S.E = S.id = S.G = S.dentro = null; history.replaceState(null, '', location.pathname); pideCorreo(); }
export async function salirDeTodo() { await sb.auth.signOut({ scope: 'global' }); await salir(); }
function condiciones(e) {
  const c = casilla('He leído cómo funciona el portal y lo usaré solo para este encargo.', false);
  marco('Antes de entrar', h('p', {}, 'Encargo ', h('b', {}, e.ref), ' · ', e.cliente), h('ul', {},
    h('li', {}, 'Lo que subas lo ven las personas de tu empresa con acceso a este encargo y Roura Consulting. Nadie más.'),
    h('li', {}, 'Los datos se guardan cifrados en la Unión Europea (París), en la plataforma Supabase.'),
    h('li', {}, 'No subas contraseñas, claves ni datos personales que no hagan falta.'),
    h('li', {}, 'Queda registro de accesos, entregas, descargas y aprobaciones.'),
    h('li', {}, 'Al cerrar el encargo puedes descargar tus datos. Después los borramos y te damos un certificado.'),
    h('li', {}, 'Lo que preparamos te ayuda a superar la evaluación de tu cliente. No certifica el cumplimiento de DORA.')),
    h('p', { clase: 'ay' }, 'Responsable: Josep Roura Fernández (Roura Consulting). Más información y derechos en la ', h('a', { href: '/privacidad.html', target: '_blank', rel: 'noopener noreferrer' }, 'política de privacidad'), '.'),
    c, btn('Entrar', b => { if (!c.c.checked) return aviso('Marca la casilla para continuar.', true); hacer(b, async () => { await rpc('aceptar_condiciones', { p_encargo: e.id, p_version: VERSION_CONDICIONES }); await arranca(); }); }), btn('Salir', salir, 'txt'));
}
async function arranca() {
  try {
    const { data } = await sb.auth.getSession(); if (!data.session) return pideCorreo();
    S.yo = await rpc('entrar'); const n = await nivel();
    if (n.currentLevel !== 'aal2' && (n.nextLevel === 'aal2' || S.yo.consultor || S.yo.encargos.some(e => e.exige_mfa))) return await pideMfa();
    if (!S.yo.consultor && !S.yo.encargos.length) return marco('Todavía no tienes encargos', h('p', {}, 'Tu correo no tiene ningún encargo activo. Escríbenos a hola@rouraconsulting.es.'), btn('Salir', salir, 'sec'));
    S.dentro = true; await pinta();
  } catch (e) { console.warn(e); if (/JWT|401|sin_sesion|sin_permiso/i.test(e.message || '')) return salir(); marco('No se ha podido abrir', h('p', {}, textoError(e)), btn('Volver a intentar', arranca), btn('Salir', salir, 'txt')); }
}

// ---------- navegación
const PARTES = [['inicio', 'Inicio', V.inicio], ['cuestionarios', 'Cuestionarios', V.cuestionarios], ['documentos', 'Documentos', V.documentos], ['entregables', 'Entregables', V.entregables], ['plan', 'Plan de acción', V.plan], ['peticiones', 'Peticiones de tu cliente', V.peticiones], ['mensajes', 'Mensajes', V.mensajes], ['calendario', 'Calendario', V.calendario], ['equipo', 'Equipo y seguridad', V.equipo]];
const INT = [['analisis', 'Análisis', C.analisis], ['interno', 'Notas, horas y archivos', C.interno], ['ajustes', 'Ajustes y cierre', C.ajustes]];
const GEN = { cli: [['resumen', 'Resumen', G.resumen], ['bancos', 'Bancos y aseguradoras', G.bancos], ['historial', 'Entregables e historial', G.historial], ['agenda', 'Agenda', G.agenda]],
  rc: [['panel', 'Encargos', () => G.panel(C.nuevo)], ['clientes', 'Clientes', id => G.clientes(id, C.nuevo)], ['bancos', 'Bancos y aseguradoras', G.bancos], ['historial', 'Entregables e historial', G.historial], ['agenda', 'Agenda', G.agenda], ['negocio', 'Negocio', G.negocio]] };
let turno = 0;
export async function recarga() { if (!S.id) return pinta(true); S.E = await cargaEncargo(S.id, S.yo.consultor); await pinta(true); }
export async function pinta(sinCargar) {
  const t = ++turno; if (!S.yo) return arranca();
  const [id, parte = 'inicio', ...resto] = location.hash.slice(1).split('/').map(decodeURIComponent);
  try {
    const gen = S.yo.consultor ? GEN.rc : GEN.cli;
    if (!id && !S.yo.consultor && S.yo.encargos.length === 1) return void history.replaceState(null, '', '#' + S.yo.encargos[0].id), pinta();
    const g = !id ? gen[0] : gen.find(x => x[0] === id);
    if (g) {
      S.id = S.E = null; S.comoCliente = false; await G.carga(); if (t !== turno) return; const y = sinCargar ? scrollY : 0, v = await g[2](...(id ? [parte === 'inicio' ? undefined : parte, ...resto] : [])); if (t !== turno) return;
      cascaron(g[0], v, gen, true); scrollTo(0, y); if (!sinCargar) $('main h1')?.focus?.(); return; }
    const mio = S.yo.encargos.find(e => e.id === id);
    if (!S.yo.consultor) { if (!mio) return ir(''); if (!mio.acepto) return condiciones(mio); }
    if (S.id !== id || !S.E || !sinCargar) { const E = await cargaEncargo(id, S.yo.consultor); if (t !== turno) return; S.E = E; S.id = id; if (!S.yo.consultor) { S.visto ||= {}; S.visto[id] ??= miembro()?.visto_en || '1970'; } }
    const todas = esCons() ? PARTES.concat(INT) : PARTES, p = todas.find(x => x[0] === parte) || todas[0];
    const y = sinCargar ? scrollY : 0, v = await p[2](...resto); if (t !== turno) return; cascaron(p[0], v, todas); scrollTo(0, y);
    if (!sinCargar) $('main h1')?.focus?.();
  } catch (e) { console.warn(e); if (t !== turno) return; if (/JWT|401/i.test(e.message || '')) return salir(); cascaron(null, nada('No se ha podido abrir', textoError(e), btn('Volver', () => ir('')))); }
}
function cascaron(parte, vista, partes, general) {
  const E = S.E, cu = E ? V.cuentas() : {};
  const cab = h('header', { clase: 'cab' }, h('a', { href: '#', clase: 'marca', 'aria-label': 'Inicio del portal' }, h('img', { src: '/assets/img/roura-consulting-horizontal-inverso.svg', alt: 'Roura Consulting', width: 140, height: 26 })),
    E && h('div', { clase: 'enc' }, h('b', {}, E.e.ref), h('span', {}, E.e.cliente)),
    h('div', { clase: 'der' }, E && S.yo.consultor && btn(S.comoCliente ? 'Volver a mi vista' : 'Ver como cliente', () => { S.comoCliente = !S.comoCliente; ir(S.id); pinta(true); }, 'claro'),
      E && h('a', { href: S.yo.consultor ? '#' : '#resumen', clase: 'b claro' }, 'Vista general'), btn('Salir', salir, 'claro')));
  const nav = partes && h('nav', { 'aria-label': general ? 'Vista general' : 'Secciones del encargo' }, partes.map(([k, t], i) => [!general && i === PARTES.length && h('span', { clase: 'sep' }, 'Solo Roura Consulting'),
    h('a', { href: general ? '#' + (k === 'panel' ? '' : k) : `#${S.id}/${k}`, 'aria-current': k === parte ? 'page' : null }, h('span', {}, t), cu[k] ? h('span', { clase: 'num', 'aria-label': cu[k] + ' pendientes' }, cu[k]) : null)]));
  vacia(app, h('a', { href: '#contenido', clase: 'salta', onclick: ev => { ev.preventDefault(); $('#contenido').focus(); } }, 'Saltar al contenido'), cab, S.comoCliente && h('p', { clase: 'modo' }, 'Estás viendo el encargo como lo ve el cliente.'), h('div', { clase: 'cuerpo' + (nav ? '' : ' solo') }, nav, h('main', { id: 'contenido', tabindex: -1 }, vista)));
  document.title = (E ? E.e.ref + ' · ' : '') + 'Portal de clientes · Roura Consulting';
  const act = $('nav [aria-current]'); if (act && innerWidth < 900) act.scrollIntoView({ inline: 'center', block: 'nearest' });
}

// ---------- sesión: cierre por inactividad y datos al día
let ultimo = Date.now(), avisado = false;
for (const ev of ['pointerdown', 'keydown', 'scroll']) addEventListener(ev, () => { ultimo = Date.now(); avisado = false; }, { passive: true });
setInterval(() => {
  if (!S.yo) return; const m = (Date.now() - ultimo) / 6e4;
  if (m > MINUTOS_INACTIVIDAD) { V.guardaPendiente().finally(async () => { await salir(); aviso('Hemos cerrado la sesión por inactividad. Lo que habías escrito está guardado.'); }); }
  else if (m > MINUTOS_INACTIVIDAD - 2 && !avisado) { avisado = true; aviso('Cerraremos la sesión en 2 minutos si no hay actividad.'); }
}, 15000);
const ocupado = () => $('dialog[open]') || document.activeElement?.matches('input,textarea,select') || V.rellenando();
let fresco = Date.now();
const refresca = () => { if (S.yo && !document.hidden && !ocupado() && !$('.puerta') && Date.now() - fresco > 45000) { fresco = Date.now(); recarga().catch(() => {}); } };
setInterval(refresca, 60000); addEventListener('visibilitychange', refresca); addEventListener('hashchange', () => { if (limpiaEnlace()) { if (!S.dentro) pideCorreo(); return; } if (S.dentro) V.guardaPendiente().finally(() => pinta()); });
addEventListener('beforeunload', e => { if (V.sinGuardar()) e.preventDefault(); });
if (!listo || !window.supabase) marco('Portal en preparación', h('p', {}, 'Estará disponible en breve. Escríbenos a hola@rouraconsulting.es.')); else arranca();
