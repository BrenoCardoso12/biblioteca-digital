export const seedData = {
  users: [{ id: 1, nome: 'Administrador', email: 'admin@admin.com', senha: '123456', perfil: 'ADMIN' }],
  livros: [
    { id: 1,  titulo: 'Bíblia NVI',                       autor: 'Sociedade Bíblica Internacional', ano: 2001, categoria: 'Religião',    disponivel: false },
    { id: 2,  titulo: 'Cocoricó, é chulé, né?',           autor: 'Estúdio Alphaville',              ano: 2005, categoria: 'Infantil',    disponivel: false },
    { id: 3,  titulo: 'Dom Casmurro',                     autor: 'Machado de Assis',                ano: 1899, categoria: 'Literatura',  disponivel: false },
    { id: 4,  titulo: 'O Pequeno Príncipe',                autor: 'Antoine de Saint-Exupéry',        ano: 1943, categoria: 'Clássico',   disponivel: true  },
    { id: 5,  titulo: '1984',                             autor: 'George Orwell',                   ano: 1949, categoria: 'Distopia',   disponivel: true  },
    { id: 6,  titulo: 'Harry Potter e a Pedra Filosofal', autor: 'J.K. Rowling',                    ano: 1997, categoria: 'Fantasia',   disponivel: true  },
    { id: 7,  titulo: 'Sapiens',                          autor: 'Yuval Noah Harari',               ano: 2011, categoria: 'Não-ficção', disponivel: true  },
    { id: 8,  titulo: 'O Alquimista',                     autor: 'Paulo Coelho',                    ano: 1988, categoria: 'Ficção',     disponivel: true  },
    { id: 9,  titulo: 'A Revolução dos Bichos',           autor: 'George Orwell',                   ano: 1945, categoria: 'Distopia',   disponivel: true  },
    { id: 10, titulo: 'Código Limpo',                     autor: 'Robert C. Martin',                ano: 2008, categoria: 'Programação',disponivel: true  },
  ]
};

export function initStorage() {
  Object.entries(seedData).forEach(([key, value]) => {
    if (!localStorage.getItem(key)) localStorage.setItem(key, JSON.stringify(value));
  });
}

export function readLocal(resource) {
  return JSON.parse(localStorage.getItem(resource) || '[]');
}

export function writeLocal(resource, data) {
  localStorage.setItem(resource, JSON.stringify(data));
}
