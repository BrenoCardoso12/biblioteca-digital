import { useEffect, useState } from 'react';
import { api } from '../services/api';
import { BookCheck, BookX, Search } from 'lucide-react';

const camposVazios = { titulo: '', autor: '', ano: '', categoria: '', disponivel: true };

export default function LivrosPage() {
  const [livros,     setLivros]     = useState([]);
  const [form,       setForm]       = useState(camposVazios);
  const [editandoId, setEditandoId] = useState(null);
  const [busca,      setBusca]      = useState('');

  async function carregar() { setLivros(await api.listar()); }
  useEffect(() => { carregar(); }, []);

  async function salvar(e) {
    e.preventDefault();
    const payload = { ...form, ano: Number(form.ano) || null };
    if (editandoId) await api.atualizar(editandoId, payload);
    else            await api.criar(payload);
    setForm(camposVazios);
    setEditandoId(null);
    carregar();
  }

  function editar(livro) {
    setEditandoId(livro.id);
    setForm({ titulo: livro.titulo, autor: livro.autor, ano: livro.ano ?? '', categoria: livro.categoria ?? '', disponivel: livro.disponivel });
  }

  async function excluir(id) {
    if (!confirm('Deseja excluir este livro?')) return;
    await api.excluir(id);
    carregar();
  }

  async function emprestar(id) { await api.emprestar(id); carregar(); }
  async function devolver(id)  { await api.devolver(id);  carregar(); }

  const filtrados = livros.filter(l =>
    JSON.stringify(l).toLowerCase().includes(busca.toLowerCase())
  );

  return (
    <div>
      <header className="page-header">
        <h1>Acervo de Livros</h1>
        <p>Cadastre, edite, exclua e gerencie empréstimos.</p>
      </header>

      <section className="grid-2">
        {/* Formulário */}
        <form className="panel" onSubmit={salvar}>
          <h2>{editandoId ? 'Editar livro' : 'Novo livro'}</h2>

          <label>Título
            <input required value={form.titulo}    onChange={e => setForm({ ...form, titulo:    e.target.value })} />
          </label>
          <label>Autor
            <input required value={form.autor}     onChange={e => setForm({ ...form, autor:     e.target.value })} />
          </label>
          <label>Ano
            <input type="number" min="0" max="2099" value={form.ano} onChange={e => setForm({ ...form, ano: e.target.value })} />
          </label>
          <label>Categoria
            <input value={form.categoria} onChange={e => setForm({ ...form, categoria: e.target.value })} />
          </label>
          <label>Status
            <select value={form.disponivel ? 'true' : 'false'} onChange={e => setForm({ ...form, disponivel: e.target.value === 'true' })}>
              <option value="true">Disponível</option>
              <option value="false">Emprestado</option>
            </select>
          </label>

          <div className="actions">
            <button className="primary">{editandoId ? 'Salvar alterações' : 'Cadastrar'}</button>
            {editandoId && (
              <button type="button" onClick={() => { setEditandoId(null); setForm(camposVazios); }}>Cancelar</button>
            )}
          </div>
        </form>

        {/* Tabela */}
        <div className="panel table-panel">
          <div className="table-top">
            <h2>Livros ({filtrados.length})</h2>
            <div style={{ position: 'relative' }}>
              <Search size={14} style={{ position: 'absolute', left: 10, top: '50%', transform: 'translateY(-50%)', color: '#667085' }} />
              <input
                placeholder="Pesquisar..."
                value={busca}
                onChange={e => setBusca(e.target.value)}
                style={{ paddingLeft: 30 }}
              />
            </div>
          </div>

          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>Título</th><th>Autor</th><th>Ano</th><th>Categoria</th><th>Status</th><th>Ações</th>
                </tr>
              </thead>
              <tbody>
                {filtrados.map(l => (
                  <tr key={l.id}>
                    <td style={{ fontWeight: 600 }}>{l.titulo}</td>
                    <td>{l.autor}</td>
                    <td>{l.ano ?? '—'}</td>
                    <td>{l.categoria ?? '—'}</td>
                    <td>
                      <span className={l.disponivel ? 'badge-ok' : 'badge-err'}>
                        {l.disponivel ? 'Disponível' : 'Emprestado'}
                      </span>
                    </td>
                    <td className="row-actions">
                      {l.disponivel
                        ? <button title="Emprestar" onClick={() => emprestar(l.id)} style={{ background: '#fef3c7', color: '#92400e' }}>
                            <BookX size={14} /> Emprestar
                          </button>
                        : <button title="Devolver" onClick={() => devolver(l.id)} style={{ background: '#dcfce7', color: '#166534' }}>
                            <BookCheck size={14} /> Devolver
                          </button>
                      }
                      <button onClick={() => editar(l)}>Editar</button>
                      <button className="danger" onClick={() => excluir(l.id)}>Excluir</button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
            {filtrados.length === 0 && <p className="empty">Nenhum livro encontrado.</p>}
          </div>
        </div>
      </section>
    </div>
  );
}
