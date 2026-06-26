import { BookOpen, LogOut, BookMarked, BarChart3 } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export default function Layout({ page, setPage, children }) {
  const { user, logout } = useAuth();
  const links = [
    { key: 'dashboard', label: 'Dashboard',  icon: BarChart3   },
    { key: 'livros',    label: 'Acervo',      icon: BookMarked  },
  ];
  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand"><BookOpen /> <span>Biblioteca Digital</span></div>
        <nav>
          {links.map(({ key, label, icon: Icon }) => (
            <button key={key} className={page === key ? 'active' : ''} onClick={() => setPage(key)}>
              <Icon size={18} />{label}
            </button>
          ))}
        </nav>
        <div className="user-box">
          <strong>{user?.nome}</strong>
          <small>{user?.email}</small>
          <button onClick={logout} className="logout"><LogOut size={16} /> Sair</button>
        </div>
      </aside>
      <main className="content">{children}</main>
    </div>
  );
}
