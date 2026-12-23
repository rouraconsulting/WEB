import { URL_API, CLAVE_PUBLICA } from './config.js';
// La sesión vive solo en esta pestaña: al cerrarla, desaparece, y otras páginas de la web no la ven.
export const listo = !!CLAVE_PUBLICA;
export const sb = listo && window.supabase.createClient(URL_API, CLAVE_PUBLICA, { auth: { storage: window.sessionStorage, storageKey: 'rc-portal', persistSession: true, autoRefreshToken: true, detectSessionInUrl: false } });
const lim = async p => { const { data, error } = await p; if (error) throw error; return data; };
export const rpc = (f, a) => lim(sb.rpc(f, a));
export const crea = (t, d) => lim(sb.from(t).insert(d));
export const cambia = async (t, id, d) => { const r = await lim(sb.from(t).update(d).eq('id', id).select('id')); if (!r.length) throw new Error('sin_permiso'); };
export const borra = async (t, id) => { const r = await lim(sb.from(t).delete().eq('id', id).select('id')); if (!r.length) throw new Error('sin_permiso'); };
export const lee = (t, q = x => x) => lim(q(sb.from(t).select('*')));
const MIME = { pdf: 'application/pdf', doc: 'application/msword', docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', xls: 'application/vnd.ms-excel', xlsx: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
  ppt: 'application/vnd.ms-powerpoint', pptx: 'application/vnd.openxmlformats-officedocument.presentationml.presentation', odt: 'application/vnd.oasis.opendocument.text', ods: 'application/vnd.oasis.opendocument.spreadsheet', csv: 'text/csv', txt: 'text/plain', md: 'text/plain',
  json: 'application/json', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', zip: 'application/zip' };
export const ACEPTA = Object.keys(MIME).concat('eml', 'msg').map(x => '.' + x).join(',');
export async function sube(encargo, carpeta, f, x = {}) {
  if (f.size > 52428800) throw new Error('exceeded'); if (!f.size) throw new Error('no_llego');
  const mime = MIME[(f.name.split('.').pop() || '').toLowerCase()] || 'application/octet-stream';
  const datos = await f.arrayBuffer(), sha = [...new Uint8Array(await crypto.subtle.digest('SHA-256', datos))].map(b => b.toString(16).padStart(2, '0')).join('');
  const r = await rpc('registrar_archivo', { p_encargo: encargo, p_carpeta: carpeta, p_nombre: f.name.slice(-200), p_tamano: f.size, p_mime: mime, p_solicitud: x.solicitud || null, p_pregunta: x.pregunta || null, p_descripcion: x.descripcion || '' });
  await lim(sb.storage.from('encargos').upload(r.ruta, new Blob([datos], { type: mime }), { contentType: mime, upsert: false, cacheControl: '0' }));
  await rpc('confirmar_archivo', { p_archivo: r.id, p_sha256: sha }); return r.id;
}
export async function baja(a) {
  const { signedUrl } = await lim(sb.storage.from('encargos').createSignedUrl(a.ruta, 60, { download: a.nombre }));
  rpc('registrar_descarga', { p_archivo: a.id }).catch(() => {});
  const l = document.createElement('a'); l.href = signedUrl; l.rel = 'noopener noreferrer'; l.download = a.nombre; document.body.append(l); l.click(); l.remove();
}
export async function elimina(a) { const ruta = await rpc('retirar_archivo', { p_archivo: a.id }); await lim(sb.storage.from('encargos').remove([ruta])); }
export async function vaciaAlmacen(encargo, archivos) { const r = archivos.map(a => a.ruta); for (let i = 0; i < r.length; i += 100) await lim(sb.storage.from('encargos').remove(r.slice(i, i + 100))); }
const TABLAS = ['encargos', 'miembros', 'formularios', 'solicitudes', 'archivos', 'acciones', 'peticiones', 'hitos', 'mensajes', 'actividad', 'horas', 'envios', 'encargo_entidades'];
export async function encargo(id, consultor) {
  const E = {}, t = consultor ? TABLAS.concat('notas', 'gestion') : TABLAS;
  const orden = { encargos: null, miembros: 'creado_en', formularios: 'orden', solicitudes: 'orden', archivos: 'creado_en', acciones: 'orden', peticiones: 'creado_en', hitos: 'orden', mensajes: 'en', horas: 'fecha', notas: 'en', envios: 'enviado_en' };
  await Promise.all(t.map(async n => { E[n] = await lee(n, q => { q = q.eq(n === 'encargos' ? 'id' : 'encargo_id', id); return n === 'actividad' ? q.order('en', { ascending: false }).limit(200) : orden[n] ? q.order(orden[n]) : q; }); }));
  if (!E.encargos[0]) throw new Error('sin_permiso');
  const fs = E.formularios.map(f => f.id), as = E.archivos.map(a => a.id);
  [E.entidades, E.marcas, E.respuestas, E.entregas, E.aprobaciones] = await Promise.all([lee('entidades', q => q.eq('empresa_id', E.encargos[0].empresa_id).order('nombre')), fs.length ? lee('marcas', q => q.in('formulario_id', fs)) : [], Promise.all(fs.map(f => lee('respuestas', q => q.eq('formulario_id', f)))).then(x => x.flat()), fs.length ? lee('entregas', q => q.in('formulario_id', fs).order('en')) : [], as.length ? lee('aprobaciones', q => q.in('archivo_id', as).order('en')) : []]);
  E.e = E.encargos[0]; E.ent = Object.fromEntries(E.entidades.map(x => [x.id, x])); E.bancos = E.encargo_entidades.map(x => E.ent[x.entidad_id]).filter(Boolean); E.M = {}; for (const m of E.marcas) (E.M[m.formulario_id] ||= {})[m.pregunta] = m; E.R = {}; for (const r of E.respuestas) (E.R[r.formulario_id] ||= {})[r.pregunta] = r; return E;
}

// Copia un archivo de otro encargo de la misma empresa: pasa por las mismas reglas que una subida nueva.
export async function reutiliza(a, encargo, x) {
  const { signedUrl } = await lim(sb.storage.from('encargos').createSignedUrl(a.ruta, 60)), r = await fetch(signedUrl); if (!r.ok) throw new Error('no_llego');
  return sube(encargo, 'cliente', new File([await r.blob()], a.nombre), x);
}
