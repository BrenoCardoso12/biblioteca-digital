import React, { createContext, useContext, useEffect, useMemo, useState } from 'react';
import { api } from '../services/api';
import { initStorage } from '../services/storage';

const AuthContext = createContext(null);
export const useAuth = () => useContext(AuthContext);

export function AuthProvider({ children }) {
  const [session, setSession] = useState(() => JSON.parse(localStorage.getItem('session') || 'null'));

  useEffect(() => { initStorage(); }, []);

  async function login(email, senha) {
    const result = await api.login(email, senha);
    localStorage.setItem('session', JSON.stringify(result));
    setSession(result);
  }

  function logout() {
    localStorage.removeItem('session');
    setSession(null);
  }

  const value = useMemo(
    () => ({ session, user: session?.user, login, logout, isLogged: Boolean(session) }),
    [session]
  );
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}
