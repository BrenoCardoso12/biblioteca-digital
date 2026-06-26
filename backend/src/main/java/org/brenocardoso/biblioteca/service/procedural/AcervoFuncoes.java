package org.brenocardoso.biblioteca.service.procedural;

import org.brenocardoso.biblioteca.model.Livro;
import java.util.List;

public class AcervoFuncoes {

    public static Livro cadastrar_livro(String titulo, String autor, Integer ano, String categoria) {
        return new Livro(titulo, autor, ano, categoria, true);
    }

    public static List<Livro> listar_livros(List<Livro> acervo) {
        return List.copyOf(acervo);
    }

    public static Livro buscar_livro(List<Livro> acervo, String titulo) {
        return acervo.stream()
            .filter(l -> l.getTitulo().toLowerCase().contains(titulo.toLowerCase()))
            .findFirst().orElse(null);
    }

    public static boolean emprestar_livro(Livro livro) {
        if (livro == null || !livro.isDisponivel()) return false;
        livro.setDisponivel(false);
        return true;
    }

    public static boolean devolver_livro(Livro livro) {
        if (livro == null || livro.isDisponivel()) return false;
        livro.setDisponivel(true);
        return true;
    }
}
