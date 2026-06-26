# Biblioteca Digital – N2 Paradigmas de Programação

## Login
- **E-mail:** admin@admin.com
- **Senha:** 123456

## Como executar

### Backend (Java 21 + Spring Boot)
```
cd backend
./mvnw spring-boot:run
```
> Windows: `mvnw.cmd spring-boot:run`  
> Ou use o Maven instalado: `mvn spring-boot:run`  
> API disponível em **http://localhost:8080**

### Frontend (React + Vite)
```
cd frontend
npm install
npm run dev
```
> Abre em **http://localhost:5173**  
> Funciona mesmo sem o backend (dados em localStorage como fallback)

## Relatório PDF
```
python gerar_relatorio.py
```
> Gera `relatorio_paradigmas.pdf` na pasta raiz.  
> Requer: `pip install reportlab`

## Acervo inicial
10 livros, sendo 3 emprestados e 7 disponíveis:

| # | Título | Status |
|---|--------|--------|
| 1 | Bíblia NVI | Emprestado |
| 2 | Cocoricó, é chulé, né? | Emprestado |
| 3 | Dom Casmurro | Emprestado |
| 4 | O Pequeno Príncipe | Disponível |
| 5 | 1984 | Disponível |
| 6 | Harry Potter e a Pedra Filosofal | Disponível |
| 7 | Sapiens | Disponível |
| 8 | O Alquimista | Disponível |
| 9 | A Revolução dos Bichos | Disponível |
| 10 | Código Limpo | Disponível |
