import { readLocal, writeLocal } from './storage';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8080';

async function req(path, options = {}) {
  const res = await fetch(`${API_URL}${path}`, {
    headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
    ...options,
  });
  if (!res.ok) throw new Error('API indisponível');
  if (res.status === 204) return null;
  return res.json();
}

export const api = {
  // ── Livros ──────────────────────────────────────────────
  async listar(busca = '') {
    try {
      const qs = busca ? `?titulo=${encodeURIComponent(busca)}` : '';
      return await req(`/livros${qs}`);
    } catch {
      const livros = readLocal('livros');
      if (!busca) return livros;
      return livros.filter(l => JSON.stringify(l).toLowerCase().includes(busca.toLowerCase()));
    }
  },

  async criar(payload) {
    try { return await req('/livros', { method: 'POST', body: JSON.stringify(payload) }); }
    catch {
      const item = { id: Date.now(), disponivel: true, ...payload };
      writeLocal('livros', [...readLocal('livros'), item]);
      return item;
    }
  },

  async atualizar(id, payload) {
    try { return await req(`/livros/${id}`, { method: 'PUT', body: JSON.stringify(payload) }); }
    catch {
      const lista = readLocal('livros').map(l => String(l.id) === String(id) ? { ...l, ...payload } : l);
      writeLocal('livros', lista);
      return lista.find(l => String(l.id) === String(id));
    }
  },

  async excluir(id) {
    try { return await req(`/livros/${id}`, { method: 'DELETE' }); }
    catch { writeLocal('livros', readLocal('livros').filter(l => String(l.id) !== String(id))); }
  },

  async emprestar(id) {
    try { return await req(`/livros/${id}/emprestar`, { method: 'POST' }); }
    catch {
      const lista = readLocal('livros').map(l => String(l.id) === String(id) ? { ...l, disponivel: false } : l);
      writeLocal('livros', lista);
      return lista.find(l => String(l.id) === String(id));
    }
  },

  async devolver(id) {
    try { return await req(`/livros/${id}/devolver`, { method: 'POST' }); }
    catch {
      const lista = readLocal('livros').map(l => String(l.id) === String(id) ? { ...l, disponivel: true } : l);
      writeLocal('livros', lista);
      return lista.find(l => String(l.id) === String(id));
    }
  },

  async estatisticas() {
    try { return await req('/livros/estatisticas'); }
    catch {
      const livros = readLocal('livros');
      const disponiveis = livros.filter(l => l.disponivel).length;
      const emprestados = livros.filter(l => !l.disponivel).length;
      return { total: livros.length, disponiveis, emprestados, titulos: livros.map(l => l.titulo) };
    }
  },

  // ── Auth ─────────────────────────────────────────────────
  async login(email, senha) {
    try { return await req('/auth/login', { method: 'POST', body: JSON.stringify({ email, senha }) }); }
    catch {
      const user = readLocal('users').find(u => u.email === email && u.senha === senha);
      if (!user) throw new Error('E-mail ou senha inválidos');
      return { token: 'local-token', user };
    }
  },
};
