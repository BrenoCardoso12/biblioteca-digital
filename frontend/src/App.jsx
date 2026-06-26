import { useState } from 'react';
import { AuthProvider, useAuth } from './context/AuthContext';
import Layout from './components/Layout';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import LivrosPage from './pages/LivrosPage';

function PrivateApp() {
  const { isLogged } = useAuth();
  const [page, setPage] = useState('dashboard');
  if (!isLogged) return <Login />;
  return (
    <Layout page={page} setPage={setPage}>
      {page === 'dashboard' && <Dashboard />}
      {page === 'livros'    && <LivrosPage />}
    </Layout>
  );
}

export default function App() {
  return <AuthProvider><PrivateApp /></AuthProvider>;
}
