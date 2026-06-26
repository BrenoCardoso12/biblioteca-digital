package org.brenocardoso.biblioteca.controller;

import org.brenocardoso.biblioteca.dto.EstatisticasDTO;
import org.brenocardoso.biblioteca.model.Livro;
import org.brenocardoso.biblioteca.service.oo.Biblioteca;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/livros")
@CrossOrigin(origins = "*")
public class LivroController {

    private final Biblioteca biblioteca;
    public LivroController(Biblioteca biblioteca) { this.biblioteca = biblioteca; }

    @GetMapping
    public List<Livro> listar(@RequestParam(required = false) String titulo) {
        if (titulo != null && !titulo.isBlank()) return biblioteca.buscar_por_titulo(titulo);
        return biblioteca.listar_livros();
    }
    @PostMapping
    public Livro cadastrar(@RequestBody Livro livro) { return biblioteca.adicionar_livro(livro); }
    @PutMapping("/{id}")
    public Livro atualizar(@PathVariable Long id, @RequestBody Livro livro) { return biblioteca.atualizar_livro(id, livro); }
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> excluir(@PathVariable Long id) { biblioteca.remover_livro(id); return ResponseEntity.noContent().build(); }
    @PostMapping("/{id}/emprestar")
    public Livro emprestar(@PathVariable Long id) { return biblioteca.emprestar(id); }
    @PostMapping("/{id}/devolver")
    public Livro devolver(@PathVariable Long id) { return biblioteca.devolver(id); }
    @GetMapping("/estatisticas")
    public EstatisticasDTO estatisticas() { return biblioteca.gerar_relatorio(); }
}
