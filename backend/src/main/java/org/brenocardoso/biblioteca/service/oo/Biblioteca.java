package org.brenocardoso.biblioteca.service.oo;

import org.brenocardoso.biblioteca.dto.EstatisticasDTO;
import org.brenocardoso.biblioteca.model.Livro;
import org.brenocardoso.biblioteca.repository.LivroRepository;
import org.brenocardoso.biblioteca.service.funcional.BibliotecaFuncional;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class Biblioteca {

    private final LivroRepository repositorio;

    public Biblioteca(LivroRepository repositorio) { this.repositorio = repositorio; }

    public Livro adicionar_livro(Livro livro) { return repositorio.save(livro); }
    public List<Livro> listar_livros() { return repositorio.findAll(); }
    public Livro buscar_livro(Long id) {
        return repositorio.findById(id).orElseThrow(() -> new RuntimeException("Livro nao encontrado: " + id));
    }
    public List<Livro> buscar_por_titulo(String titulo) { return repositorio.findByTituloContainingIgnoreCase(titulo); }
    public Livro emprestar(Long id) { Livro l = buscar_livro(id); l.emprestar(); return repositorio.save(l); }
    public Livro devolver(Long id)  { Livro l = buscar_livro(id); l.devolver();  return repositorio.save(l); }
    public void remover_livro(Long id) { repositorio.deleteById(id); }
    public Livro atualizar_livro(Long id, Livro dados) {
        Livro l = buscar_livro(id);
        l.setTitulo(dados.getTitulo()); l.setAutor(dados.getAutor());
        l.setAno(dados.getAno());       l.setCategoria(dados.getCategoria());
        l.setDisponivel(dados.isDisponivel());
        return repositorio.save(l);
    }
    public EstatisticasDTO gerar_relatorio() {
        return BibliotecaFuncional.calcular_estatisticas(repositorio.findAll());
    }
}
