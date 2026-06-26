import { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { BookOpen } from 'lucide-react';

export default function Login() {
  const { login } = useAuth();
  const [form, setForm] = useState({ email: 'admin@admin.com', senha: '123456' });
  const [erro, setErro] = useState('');

  async function handleSubmit(e) {
    e.preventDefault();
    setErro('');
    try { await login(form.email, form.senha); }
    catch (err) { setErro(err.message); }
  }

  return (
    <section className="login-page">
      <form className="login-card" onSubmit={handleSubmit}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginBottom: 4 }}>
          <BookOpen size={32} color="#2563eb" />
          <h1 style={{ margin: 0 }}>Biblioteca Digital</h1>
        </div>
        <p>Acesse para gerenciar o acervo de livros.</p>
        {erro && <div className="alert">{erro}</div>}
        <label>E-mail<input value={form.email} onChange={e => setForm({ ...form, email: e.target.value })} /></label>
        <label>Senha<input type="password" value={form.senha} onChange={e => setForm({ ...form, senha: e.target.value })} /></label>
        <button className="primary">Entrar</button>
        <small>admin@admin.com / 123456</small>
      </form>
    </section>
  );
}
